"""M2 · Revisiones del corte: microcortes del microfono, finales de palabra y saltos de imagen (videos sinteticos)."""
import json
import shutil
import subprocess
import wave
from pathlib import Path

import numpy as np
import pytest
import yaml

from app import cli
from app.render import revision
from app.render.cuts import Cortador, calcular_db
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


# ---------- audio sintetico ----------
def _voz(rng, d):
    n = int(SR * d)
    t = np.arange(n) / SR
    return 0.25 * np.sin(2 * np.pi * 180 * t) * (1 + 0.3 * np.sin(2 * np.pi * 3 * t)) + 0.05 * rng.normal(0, 1, n)


def _sala(rng, d):
    return 0.001 * rng.normal(0, 1, int(SR * d))


def _audio(microcorte_en: float | None = None) -> np.ndarray:
    """sala 1 s, voz 2 s, sala 0,6 s, voz 1 s, sala 0,4 s. El microcorte: 30 ms de relleno liso que se apaga."""
    rng = np.random.default_rng(1)
    x = np.concatenate([_sala(rng, 1.0), _voz(rng, 2.0), _sala(rng, 0.6), _voz(rng, 1.0), _sala(rng, 0.4)])
    if microcorte_en is not None:
        a, n = int(microcorte_en * SR), int(0.03 * SR)
        t = np.arange(n) / SR
        x[a:a + n] = 0.05 * np.sin(2 * np.pi * 1000 * t) * 10 ** (-(np.arange(n) / n * 30) / 20)
    return x


def _escribir_wav(p: Path, x: np.ndarray, sr: int = SR):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def _video_con_audio(path: Path, x: np.ndarray, fondo: str = "color=gray:s=640x360:r=30") -> Path:
    wav = path.with_suffix(".wav")
    _escribir_wav(wav, x)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"{fondo}:d={len(x) / SR}",
                    "-i", str(wav), "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    str(path)], check=True)
    wav.unlink()
    return path


# ---------- microcortes ----------
def test_detecta_un_microcorte_insertado_y_no_inventa_en_audio_limpio():
    assert revision.buscar_microcortes(_audio()[:, None]) == []
    (d, h), = revision.buscar_microcortes(_audio(2.0)[:, None])
    assert abs(d - 2.0) <= 0.003 and 0.02 <= h - d <= 0.05


def test_la_reparacion_quita_el_microcorte_sin_cambiar_el_largo():
    x = _audio(2.0)[:, None]
    (d, h), = revision.buscar_microcortes(x)
    y = revision.reparar(x, d, h)
    assert y is not None and y.shape == x.shape
    assert revision.buscar_microcortes(y) == []
    # fuera de la ventana tocada (pausa anterior .. microcorte) todo queda igual: la sincronia no cambia
    assert np.array_equal(y[: int(0.9 * SR)], x[: int(0.9 * SR)])
    assert np.array_equal(y[int(2.1 * SR):], x[int(2.1 * SR):])


def test_sin_tono_de_sala_cerca_no_se_repara():
    rng = np.random.default_rng(2)
    x = _voz(rng, 3.0)  # voz continua, sin pausas: repetir "sala" seria repetir voz
    a, n = int(2.0 * SR), int(0.03 * SR)
    x[a:a + n] = 0.05 * np.sin(2 * np.pi * 1000 * np.arange(n) / SR) * 10 ** (-(np.arange(n) / n * 30) / 20)
    (d, h), = revision.buscar_microcortes(x[:, None])
    assert revision.reparar(x[:, None], d, h) is None


@needs_ffmpeg
def test_revisar_audio_encuentra_el_microcorte_en_un_video_aac_y_lo_repara(tmp_path):
    v = _video_con_audio(tmp_path / "v.mp4", _audio(2.0))
    ra = revision.revisar_audio(v, [(0.9, 4.4)], True, tmp_path)
    (m,), wav = ra.microcortes, ra.wav
    assert abs(m.desde - 2.0) < 0.01 and m.reparado and wav.is_file()
    rep = revision.cargar_audio(wav)
    assert revision.buscar_microcortes(rep) == []
    avisos = revision.texto_microcortes(ra, lambda t: t - 0.9)
    assert avisos == ["microcorte del micrófono en el segundo 1,1 del clip (30 ms): reparado."]


@needs_ffmpeg
def test_un_microcorte_fuera_del_clip_no_se_avisa(tmp_path):
    v = _video_con_audio(tmp_path / "v.mp4", _audio(2.0))
    assert revision.revisar_audio(v, [(3.6, 4.6)], True, tmp_path).microcortes == []


# ---------- finales de palabra ----------
def _db(tmp_path, segmentos):
    rng = np.random.default_rng(0)
    partes = [rng.normal(0, 0.0005, int(16000 * d)) if a == 0 else
              a * np.sin(2 * np.pi * 220 * np.arange(int(16000 * d)) / 16000) for d, a in segmentos]
    wav = tmp_path / "a.wav"
    _escribir_wav(wav, np.concatenate(partes), 16000)
    return calcular_db(wav, TPL.cortes.paso_s)


def test_ninguna_palabra_queda_cortada_al_final_de_un_tramo(tmp_path):
    # voz fuerte 1-2 s; «mundos» termina en 2,3 s con una cola suave que la energia no ve. La pausa
    # hasta 3 s se corta (regla v1) y el corte cae a 0,08 s del fin de la energia, dentro de la palabra.
    db = _db(tmp_path, [(1, 0), (1, .3), (1, 0), (1, .3), (1, 0)])
    words = [("hola", 1.0, 1.4), ("mundos", 1.5, 2.3), ("mas", 3.0, 3.8)]
    pieces = Cortador(db, words, TPL.cortes, TPL.cortes.reglas["v1"]).calcular([(1.0, 3.8)])
    assert len(pieces) == 2 and pieces[0][1] < 2.3  # sin la revision, el corte se come el final de «mundos»
    nuevas, n = revision.proteger_finales(pieces, words, 0.02)
    assert n >= 1
    for p, q in nuevas:
        ultima = max(e for _, s, e in words if p - 0.05 <= s < q)
        assert q >= ultima + 0.02 - 1e-9, (p, q, ultima)
    assert nuevas[0][1] < nuevas[1][0]  # no se pisa con el tramo siguiente


def test_proteger_finales_respeta_los_cortes_a_mano_y_la_palabra_siguiente():
    words = [("a", 0.0, 1.0), ("b", 1.0, 1.5)]
    assert revision.proteger_finales([(0.0, 0.9)], words, 0.02, fijos=[0.9]) == ([(0.0, 0.9)], 0)
    # «b» empieza justo donde termina «a»: no se alarga dentro de una palabra que no es del tramo
    assert revision.proteger_finales([(0.0, 0.95)], words, 0.02)[0] == [(0.0, 1.0)]
    assert revision.proteger_finales([(0.0, 0.9)], words, 0) == ([(0.0, 0.9)], 0)


# ---------- saltos de imagen ----------
def _video_dos_escenas(path: Path) -> Path:
    """0-4 s testsrc2, 4-8 s barras de color; con ruido para que haya movimiento normal entre cuadros."""
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=640x360:r=30:d=4",
                    "-f", "lavfi", "-i", "smptehdbars=s=640x360:r=30:d=4", "-f", "lavfi", "-i", "sine=f=220:d=8",
                    "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0,noise=alls=12:allf=t[v]", "-map", "[v]",
                    "-map", "2:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(path)], check=True)
    return path


@needs_ffmpeg
def test_detecta_un_salto_de_imagen_insertado_y_no_una_union_suave(tmp_path):
    v = _video_dos_escenas(tmp_path / "j.mp4")
    rc = revision.filtro_recorte(1080, 1920, 0.5)
    salto = revision.medir_saltos(v, [(0.5, 2.0), (5.0, 7.0)], rc)
    suave = revision.medir_saltos(v, [(0.5, 1.5), (1.7, 3.0)], rc)
    seguidos = revision.medir_saltos(v, [(0.5, 1.5), (1.5, 3.0)], rc)  # no es un corte: no se mide
    assert salto[0][2] >= 3 and suave[0][2] < 3 and seguidos == []
    avisos = revision.texto_saltos(salto + suave, [(0.5, 2.0), (5.0, 7.0)], 3.0, lambda t: 1.5)
    assert len(avisos) == 1 and avisos[0].startswith("salto de imagen brusco en el segundo 1,5 del clip")


# ---------- de punta a punta con el CLI ----------
@pytest.fixture
def plantillas(tmp_path, monkeypatch):
    """demo real (trae `revision`) y una copia sin el bloque, para ver que sin la opcion nada cambia."""
    tdir = tmp_path / "templates"
    shutil.copytree(RAIZ / "templates", tdir, ignore=shutil.ignore_patterns("lut", "musica"))
    (tdir / "musica").mkdir()
    d = yaml.safe_load((tdir / "demo.yaml").read_text(encoding="utf-8"))
    d.pop("revision")
    d["nombre"] = "sinrev"
    (tdir / "sinrev.yaml").write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    monkeypatch.setenv("TEMPLATES_DIR", str(tdir))
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    return tmp_path


def _editar(tmp: Path, video: Path, receta: dict, plantilla: str, palabras, capsys) -> str:
    r = tmp / "r.json"
    r.write_text(json.dumps(receta), encoding="utf-8")
    t = tmp / "t.json"
    t.write_text(json.dumps({"words": palabras}), encoding="utf-8")
    code = cli.main(["editar", "--video", str(video), "--receta", str(r), "--plantilla", plantilla,
                     "--salida", str(tmp / f"{plantilla}.mp4"), "--transcripcion", str(t)])
    out = capsys.readouterr().out
    assert code == 0, out
    return out


PALABRAS = [{"word": "Hola", "start": 1.0, "end": 1.6}, {"word": "a", "start": 1.7, "end": 2.4},
            {"word": "todos.", "start": 3.6, "end": 4.5}]


@needs_ffmpeg
def test_editar_avisa_y_repara_el_microcorte_y_sin_la_opcion_no_hace_nada(plantillas, capsys):
    v = _video_con_audio(plantillas / "v.mp4", _audio(2.0))
    receta = {"nombre": "m", "piezas": [[0.9, 4.6]]}
    out = _editar(plantillas, v, receta, "demo", PALABRAS, capsys)
    assert "aviso: microcorte del micrófono en el segundo 1,1 del clip (30 ms): reparado." in out
    final = revision.cargar_audio(plantillas / "demo.mp4")
    assert revision.buscar_microcortes(final) == []
    out = _editar(plantillas, v, receta, "sinrev", PALABRAS, capsys)
    assert "microcorte" not in out


@needs_ffmpeg
def test_editar_avisa_el_salto_de_imagen_en_la_union(plantillas, capsys):
    v = _video_dos_escenas(plantillas / "j.mp4")
    palabras = [{"word": "uno", "start": 0.6, "end": 1.8}, {"word": "dos.", "start": 5.1, "end": 6.8}]
    out = _editar(plantillas, v, {"nombre": "j", "piezas": [[0.5, 2.0], [5.0, 7.0]]}, "demo", palabras, capsys)
    assert "aviso: salto de imagen brusco en el segundo 1,5 del clip" in out
