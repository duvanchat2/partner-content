"""M3 · Musica con ducking y control de volumen y pico real, con audio y video sinteticos."""
import json
import shutil
import subprocess
import wave
from pathlib import Path

import numpy as np
import pytest
import yaml

from app import cli
from app.render import graph, mezcla, subs
from app.render.receta import Receta
from app.templates.loader import load_template

RAIZ = Path(__file__).resolve().parent.parent
TPL = load_template("kenny", RAIZ / "templates")
SR = 48000


def _ffmpeg_ok() -> bool:
    if not shutil.which("ffmpeg"):
        return False
    f = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout
    return all(x in f for x in (" subtitles ", " loudnorm ", " alimiter "))


needs_ffmpeg = pytest.mark.skipif(not _ffmpeg_ok(), reason="requiere FFmpeg con subtitles/loudnorm/alimiter")


# ---------- envolvente ----------
def test_las_regiones_de_voz_unen_pausas_cortas_y_siguen_los_cortes():
    words = [("a", 1.0, 1.4), ("b", 1.6, 2.0), ("c", 2.8, 3.2), ("fuera", 5.0, 5.5), ("d", 6.0, 6.4)]
    pieces = [(0.0, 4.0), (6.0, 7.0)]
    reg = mezcla.regiones_voz(words, pieces, {}, subs.a_salida)
    # «a» y «b» (0,2 s de pausa) van juntas; «fuera» no esta en el clip; «d» empieza en 4,0 s del clip
    assert reg == [(1.0, 2.0), (2.8, 3.2), (4.0, 4.4)]


def _evaluar(filtro: str, t: float) -> float:
    """Evalua en Python la expresion de volumen que genera filtro_ducking."""
    expr = filtro.split("'")[1]
    expr = expr.replace("pow", "_pow").replace("clip", "_clip")
    return eval(expr, {"_pow": pow, "_clip": lambda x, a, b: max(a, min(b, x)), "min": min, "t": t})  # noqa: S307


def test_la_musica_baja_lo_pedido_mientras_se_habla_y_vuelve_en_las_pausas():
    f = mezcla.filtro_ducking([(1.0, 2.0), (4.0, 5.0)], 10)
    assert f.startswith(",volume='") and f.endswith(":eval=frame")
    db = lambda t: 20 * np.log10(_evaluar(f, t))  # noqa: E731
    assert abs(db(1.5) + 10) < 1e-6 and abs(db(4.5) + 10) < 1e-6    # bajo la voz: -10 dB
    assert abs(db(0.3)) < 1e-6 and abs(db(3.0)) < 1e-6              # en las pausas: vuelve a 0 dB
    assert -10 < db(2.2) < 0                                         # rampa de vuelta, sin saltos
    assert mezcla.filtro_ducking([], 10) == "" and mezcla.filtro_ducking([(1, 2)], 0) == ""


def test_sin_ducking_el_filtro_de_audio_no_cambia():
    r = Receta(piezas=[(1, 3)], musica="m.mp3")
    antes = graph.construir_audio([(1, 3)], r, TPL, 2.0, 0.1, None, {"musica": 1}, -15)
    assert "eval=frame" not in antes
    con = graph.construir_audio([(1, 3)], r, TPL, 2.0, 0.1, None, {"musica": 1}, -15, None, ",volume='1':eval=frame")
    assert con.replace(",volume='1':eval=frame", "") == antes


# ---------- de punta a punta ----------
def _wav(p: Path, x: np.ndarray):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def _voz(d):
    t = np.arange(int(SR * d)) / SR
    return 0.5 * np.sin(2 * np.pi * 200 * t) * (1 + 0.4 * np.sin(2 * np.pi * 4 * t)) / 1.4


def _sala(d):
    return np.zeros(int(SR * d)) + 1e-4 * np.random.default_rng(0).normal(0, 1, int(SR * d))


@pytest.fixture
def entorno(tmp_path, monkeypatch):
    """demo a -14 LUFS con ducking de 10 dB y pico real -1 dBTP, y una musica sintetica fuerte (tono de 1 kHz)."""
    tdir = tmp_path / "templates"
    shutil.copytree(RAIZ / "templates", tdir, ignore=shutil.ignore_patterns("lut", "musica"))
    (tdir / "musica").mkdir()
    t = np.arange(SR * 10) / SR
    _wav(tdir / "musica" / "m.wav", 0.95 * np.sin(2 * np.pi * 1000 * t))  # picos casi a 0 dBFS
    d = yaml.safe_load((tdir / "demo.yaml").read_text(encoding="utf-8"))
    d["audio"].update(objetivo_lufs=-14, ducking_db=10, pico_real_max=-1.0)
    (tdir / "demo.yaml").write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    monkeypatch.setenv("TEMPLATES_DIR", str(tdir))
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    return tmp_path


def _goertzel_db(x: np.ndarray, f: float) -> float:
    n = len(x)
    k = np.exp(-2j * np.pi * f * np.arange(n) / SR)
    return 20 * np.log10(abs(np.dot(x, k)) / n + 1e-12)


@needs_ffmpeg
def test_musica_con_ducking_mide_menos_14_lufs_y_pico_real_bajo_menos_1(entorno, capsys):
    # voz 1-3 s y 4,5-6,5 s; pausa en medio (3-4,5 s): ahi la musica debe volver
    x = np.concatenate([_sala(1), _voz(2), _sala(1.5), _voz(2), _sala(1)])
    wav = entorno / "v.wav"
    _wav(wav, x)
    v = entorno / "v.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=gray:s=320x568:r=30:d=7.5",
                    "-i", str(wav), "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(v)],
                   check=True)
    palabras = [{"word": "uno", "start": 1.0, "end": 3.0}, {"word": "dos.", "start": 4.5, "end": 6.5}]
    (entorno / "t.json").write_text(json.dumps({"words": palabras}), encoding="utf-8")
    (entorno / "r.json").write_text(json.dumps({"nombre": "mus", "piezas": [[0.0, 7.4]], "musica": "m.wav",
                                                "mus_lufs": -26}), encoding="utf-8")
    out = entorno / "mus.mp4"
    code = cli.main(["editar", "--video", str(v), "--receta", str(entorno / "r.json"), "--plantilla", "demo",
                     "--salida", str(out), "--transcripcion", str(entorno / "t.json")])
    texto = capsys.readouterr().out
    assert code == 0, texto
    lufs, pico = mezcla.medir(out)
    assert abs(lufs - -14) <= 1.0, lufs
    assert pico < -1.0, pico
    assert "pico real" not in texto  # sin aviso: cumplio
    # la musica (1 kHz) baja bajo la voz y vuelve en la pausa
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(out), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, "<f4")
    bajo_voz = _goertzel_db(a[int(1.5 * SR):int(2.5 * SR)], 1000)
    en_pausa = _goertzel_db(a[int(3.5 * SR):int(4.2 * SR)], 1000)
    assert en_pausa - bajo_voz >= 8, (en_pausa, bajo_voz)


@needs_ffmpeg
def test_si_el_pico_real_no_cumple_se_corrige_y_se_vuelve_a_medir(entorno, tmp_path):
    """MP4 con un audio que pasa de 0 dBTP: la correccion lo deja bajo -1 dBTP y cerca del objetivo."""
    t = np.arange(SR * 3) / SR
    x = 0.999 * np.sin(2 * np.pi * 997 * t) * (0.3 + 0.7 * (np.sin(2 * np.pi * 2 * t) > 0))
    wav = tmp_path / "fuerte.wav"
    _wav(wav, x)
    mp4 = tmp_path / "f.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=gray:s=320x568:r=30:d=3",
                    "-i", str(wav), "-shortest", "-c:v", "libx264", "-c:a", "aac", str(mp4)], check=True)
    tpl = load_template("demo", entorno / "templates")
    antes = mezcla.medir(mp4)
    assert antes[1] > -1.0
    lufs, pico, n, avisos = mezcla.asegurar_volumen_y_pico(mp4, wav, tpl, tmp_path)
    assert n >= 1 and pico < -1.0 and abs(lufs - -14) <= 1.0 and avisos == [], (lufs, pico, n, avisos)
