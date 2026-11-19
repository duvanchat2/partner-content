"""POST /render: video + receta + plantilla -> MP4.

Pasos: cortes en el silencio real, subtitulos, color (LUT), mezcla de audio y exportacion.
Los temporales viven en work_dir/jobs/<id> y los borra quien llama (la API, tras enviar el MP4).
"""
import logging
import re
import shutil
import subprocess
import threading
import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from app.config import Settings
from app.render import graph, subs
from app.render.cuts import Cortador, calcular_db
from app.render.receta import Receta
from app.templates.loader import load_template, missing_assets
from app.transcribe.service import extract_audio

log = logging.getLogger("partner.render")

_ocupado = threading.Lock()  # un render a la vez: FFmpeg usa toda la CPU


class RenderError(Exception):
    """El pedido no se puede cumplir (archivo faltante, receta no soportada, FFmpeg fallo)."""


@dataclass
class Resultado:
    mp4: Path
    job: Path
    nombre: str
    duracion_s: float
    piezas: int
    segundos: dict


def _lufs(args: list[str]) -> float:
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", *args, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    if not m:
        raise RenderError("No se pudo medir el volumen: " + r.stderr.strip()[-300:])
    return float(m[-1])


AUDIO_INTENTOS = 3         # pasadas de audio para acercarse al volumen de la plantilla
TOLERANCIA_LUFS = 0.3      # diferencia aceptada respecto al objetivo
TOLERANCIA_PICO_DB = 0.1   # margen sobre el pico maximo de la plantilla (redondeos del codec)


def _medir(wav: Path) -> tuple[float, float]:
    """Volumen integrado (LUFS) y pico real (dBTP) de un audio."""
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(wav), "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True)
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    if not i or not p:
        raise RenderError("No se pudo medir el volumen final: " + r.stderr.strip()[-300:])
    return float(i[-1]), float(p[-1])


def _normalizar(palabras) -> list[tuple[str, float, float]]:
    out = []
    for w in palabras:
        if isinstance(w, dict):
            out.append((str(w["word"]).strip(), float(w["start"]), float(w["end"])))
        else:
            out.append((str(w[0]).strip(), float(w[1]), float(w[2])))
    return out


def _bajo(base: Path, rel: str, que: str) -> Path:
    p = (base / rel).resolve()
    if not p.is_relative_to(base.resolve()):
        raise RenderError(f"{que}: la ruta debe estar dentro de su carpeta")
    if not p.is_file():
        raise RenderError(f"{que} no encontrado: {rel}")
    return p


class Renderer:
    def __init__(self, settings: Settings, transcribir: Callable[[Path], dict]):
        self._s = settings
        self._transcribir = transcribir

    def render(self, video: Path, receta: Receta, plantilla: str, palabras=None) -> Resultado:
        with _ocupado:
            job = self._s.work_dir / "jobs" / uuid.uuid4().hex
            job.mkdir(parents=True)
            try:
                return self._render(job, video, receta, plantilla, palabras)
            except BaseException:
                shutil.rmtree(job, ignore_errors=True)
                raise

    def _render(self, job: Path, video: Path, receta: Receta, plantilla: str, palabras) -> Resultado:
        t_total = time.perf_counter()
        tiempos: dict[str, float] = {}
        s = self._s
        tpl = load_template(plantilla, s.templates_dir)
        faltan = missing_assets(tpl, s.templates_dir)
        if faltan:
            raise RenderError("A la plantilla le faltan archivos: " + ", ".join(faltan))

        regla_nombre = receta.reglas or tpl.cortes.regla_defecto
        if regla_nombre not in tpl.cortes.reglas:
            raise RenderError(
                f"La regla de corte '{regla_nombre}' no existe en la plantilla "
                f"(disponibles: {', '.join(tpl.cortes.reglas)})"
            )
        regla = tpl.cortes.reglas[regla_nombre]

        musica = mejorada = None
        if receta.musica:
            musica = _bajo(s.templates_dir / tpl.audio.musica.carpeta, receta.musica, "Musica")
        if receta.mejorada:
            mejorada = _bajo(s.media_dir, receta.mejorada, "Voz mejorada")

        # palabras: las de la peticion o las del transcriptor configurado
        t0 = time.perf_counter()
        if palabras:
            words = _normalizar(palabras)
        else:
            words = _normalizar(self._transcribir(video)["words"])
        tiempos["palabras_s"] = round(time.perf_counter() - t0, 2)

        # cortes
        t0 = time.perf_counter()
        tramos = receta.tramos
        if receta.piezas:
            pieces = [(float(p), float(q)) for p, q in receta.piezas]
        else:
            wav = job / "audio.wav"
            extract_audio(video, wav)
            db = calcular_db(wav, tpl.cortes.paso_s)
            pieces = Cortador(db, words, tpl.cortes, regla, receta.sin_huecos).calcular(
                tramos, receta.tope, receta.piso)
        if not pieces:
            raise RenderError("Los cortes no dejaron ningun tramo")
        dur = sum(q - p for p, q in pieces)
        tiempos["cortes_s"] = round(time.perf_counter() - t0, 2)

        # subtitulos
        ass_path = None
        if tpl.subtitulos.activo:
            items = subs.bloques(words, tramos, pieces, receta, tpl.subtitulos.max_caracteres_bloque)
            ass_path = job / "subs.ass"
            ass_path.write_text(
                subs.generar_ass(items, tpl.subtitulos, tpl.formato.ancho, tpl.formato.alto, receta.margen_v),
                encoding="utf-8",
            )
        fontsdir = None
        if tpl.subtitulos.carpeta_fuentes:
            fontsdir = str(s.templates_dir / tpl.subtitulos.carpeta_fuentes)

        # audio: volumen de la musica y de la voz mejorada
        t0 = time.perf_counter()
        mus_vol = g_mej = None
        if musica:
            objetivo = receta.mus_lufs if receta.mus_lufs is not None else tpl.audio.musica.lufs_defecto
            i_mus = _lufs(["-ss", str(receta.mus_off), "-t", f"{dur:.1f}", "-i", str(musica)])
            mus_vol = round(10 ** ((objetivo - i_mus) / 20), 3)
        if mejorada:
            i_mej = _lufs(["-i", str(mejorada)])
            g_mej = round(tpl.audio.objetivo_lufs - i_mej, 1)
        tiempos["medir_audio_s"] = round(time.perf_counter() - t0, 2)

        # pasada de audio: se mide y se corrige el objetivo de la voz hasta llegar al volumen de la plantilla
        t0 = time.perf_counter()
        entradas = graph.entradas_audio(bool(musica), bool(mejorada))
        wav_audio = job / "audio_final.wav"
        objetivo = tpl.audio.objetivo_lufs
        techo_pico = tpl.audio.pico_max_dbtp

        def pasada(voz_lufs: float) -> tuple[float, float]:
            sc = job / "audio.txt"
            sc.write_text(graph.construir_audio(pieces, receta, tpl, dur, mus_vol, g_mej, entradas, voz_lufs),
                          encoding="utf-8")
            cmd_a = graph.comando_audio(str(video), str(musica) if musica else None,
                                        str(mejorada) if mejorada else None, str(sc), str(wav_audio))
            ra = subprocess.run(cmd_a, capture_output=True, text=True)
            if ra.returncode != 0 or not wav_audio.exists():
                raise RenderError("FFmpeg fallo en el audio: " + ra.stderr.strip()[-600:])
            return _medir(wav_audio)

        voz = receta.voz_I if receta.voz_I is not None else objetivo
        pruebas: list[tuple[float, float, float]] = []  # (voz_lufs, lufs medido, pico medido)
        for _ in range(AUDIO_INTENTOS):
            i_med, pico = pasada(voz)
            pruebas.append((voz, i_med, pico))
            if abs(objetivo - i_med) <= TOLERANCIA_LUFS:
                break
            voz = round(voz + (objetivo - i_med), 1)
        validas = [p for p in pruebas if p[2] <= techo_pico + TOLERANCIA_PICO_DB] or pruebas
        mejor = min(validas, key=lambda p: abs(objetivo - p[1]))
        if mejor is not pruebas[-1]:
            pasada(mejor[0])  # el ultimo intento no fue el mejor: se rehace con el mejor
        tiempos["audio_s"] = round(time.perf_counter() - t0, 2)
        tiempos["lufs_final"], tiempos["pico_dbtp"] = mejor[1], mejor[2]
        tiempos["intentos_audio"] = len(pruebas)

        # pasada de video, con el audio ya terminado
        luts = [str(s.templates_dir / p) for p in tpl.color.lut]
        sv = job / "video.txt"
        sv.write_text(graph.construir_video(pieces, receta, tpl, dur, luts,
                                            str(ass_path) if ass_path else None, fontsdir), encoding="utf-8")
        nombre = re.sub(r"[^\w\- ]", "", receta.nombre or video.stem).strip() or "clip"
        out = job / f"{nombre}.mp4"
        t0 = time.perf_counter()
        r = subprocess.run(graph.comando_video(str(video), str(wav_audio), str(sv), str(out), tpl),
                           capture_output=True, text=True)
        tiempos["ffmpeg_video_s"] = round(time.perf_counter() - t0, 2)
        if r.returncode != 0 or not out.exists():
            raise RenderError("FFmpeg fallo: " + r.stderr.strip()[-600:])
        tiempos["total_s"] = round(time.perf_counter() - t_total, 2)
        log.info("render %s: %d piezas, %.1fs de clip, %.1fs en total", nombre, len(pieces), dur, tiempos["total_s"])
        return Resultado(out, job, nombre, round(dur, 2), len(pieces), tiempos)
