"""0.3.35 · analizar-estilo: formato, ritmo de cortes, volumen, musica de fondo y fotogramas de un video de referencia."""
import json
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pytest

from app import cli
from app.render import estilo

pytestmark = pytest.mark.skipif(not (shutil.which("ffmpeg") and shutil.which("ffprobe")),
                                reason="requiere ffmpeg y ffprobe")

SR = 48000


def _wav(path: Path, dur: float, musica: bool) -> Path:
    """Voz de mentira: rafagas de ruido de 0,35 s con pausas de 0,25 s, sobre ruido de sala a -55 dB.
    Con musica, un acorde continuo a -28 dB que se oye en las pausas."""
    rng = np.random.default_rng(7)
    t = np.arange(int(dur * SR)) / SR
    voz = rng.normal(0, 0.15, t.size) * ((t % 0.6) < 0.35)
    x = voz + rng.normal(0, 10 ** (-55 / 20), t.size)
    if musica:
        a = 10 ** (-28 / 20)
        x += a * (np.sin(2 * np.pi * 220 * t) + np.sin(2 * np.pi * 277 * t) + np.sin(2 * np.pi * 330 * t)) / 3
    path.write_bytes(b"")
    import wave
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    return path


def _video(tmp: Path, nombre: str, size: str, dur: float, escenas: int, musica: bool = False, fps: int = 30) -> Path:
    """`escenas` colores lisos distintos, uno tras otro (escenas-1 cortes), con audio de voz de mentira."""
    colores = ["black", "white", "navy", "yellow", "maroon", "cyan", "darkgreen", "pink"]
    d = dur / escenas
    entradas, filtros = [], ""
    for i in range(escenas):
        entradas += ["-f", "lavfi", "-i", f"color=c={colores[i % len(colores)]}:s={size}:r={fps}:d={d}"]
        filtros += f"[{i}:v]"
    wav = _wav(tmp / f"{nombre}.wav", dur, musica)
    out = tmp / f"{nombre}.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *entradas, "-i", str(wav), "-filter_complex",
                    f"{filtros}concat=n={escenas}:v=1:a=0[v]", "-map", "[v]", "-map", f"{escenas}:a",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)],
                   check=True)
    return out


def test_proporcion_mas_cercana():
    assert estilo.proporcion(1080, 1920) == "9:16"
    assert estilo.proporcion(720, 1280) == "9:16"
    assert estilo.proporcion(1080, 1350) == "4:5"
    assert estilo.proporcion(1000, 1010) == "1:1"
    assert estilo.proporcion(1440, 1080) == "4:3"
    assert estilo.proporcion(1920, 1080) == "16:9"


def test_fotogramas_repartidos_con_dos_en_los_primeros_3_segundos():
    for dur in (2.0, 3.5, 12.0, 95.0):
        ts = estilo.tiempos_frames(dur)
        assert len(ts) == 8 and ts == sorted(ts) and all(0 <= t < dur for t in ts)
        assert sum(t < 3 for t in ts) >= 2
    ts = estilo.tiempos_frames(60.0)
    assert ts[:2] == [0.5, 2.0] and ts[-1] > 50


def test_analizar_un_vertical_con_cortes_y_sin_musica(tmp_path, capsys):
    v = _video(tmp_path, "ref", "540x960", dur=12, escenas=6)  # 5 cortes en 12 s
    out = tmp_path / "estilo"
    assert cli.main(["analizar-estilo", "--video", str(v), "--salida", str(out)]) == 0
    texto = capsys.readouterr().out
    d = json.loads((out / "informe.json").read_text(encoding="utf-8"))
    assert (d["ancho"], d["alto"], d["proporcion"]) == (540, 960, "9:16")
    assert abs(d["fps"] - 30) < 0.01 and abs(d["duracion_s"] - 12) < 0.2
    assert d["ritmo"]["cortes"] == 5, d["ritmo"]
    assert abs(d["ritmo"]["cortes_por_minuto"] - 25) < 1 and abs(d["ritmo"]["plano_medio_s"] - 2.0) < 0.1
    assert -40 < d["audio"]["lufs_integrado"] < 0 and d["audio"]["pico_dbtp"] is not None
    assert d["musica"]["probable"] is False and d["musica"]["confianza"] in ("alta", "media")
    assert len(d["frames"]) == 8 and sum(f["segundo"] < 3 for f in d["frames"]) >= 2
    for f in d["frames"]:
        jpg = out / f["archivo"]
        assert jpg.is_file() and jpg.read_bytes()[:2] == b"\xff\xd8"
    assert "5 cortes" in texto and "9:16" in texto
    assert v.is_file()  # el video no se toca


def test_detecta_musica_de_fondo_en_las_pausas(tmp_path):
    v = _video(tmp_path, "mus", "640x360", dur=10, escenas=1, musica=True, fps=25)
    inf = estilo.analizar(v, tmp_path / "e").datos
    assert inf["proporcion"] == "16:9" and abs(inf["fps"] - 25) < 0.01
    assert inf["ritmo"]["cortes"] == 0 and inf["ritmo"]["plano_medio_s"] == pytest.approx(inf["duracion_s"], abs=0.01)
    assert inf["musica"]["probable"] is True and inf["musica"]["confianza"] in ("alta", "media"), inf["musica"]


def test_video_sin_audio_avisa_y_no_falla(tmp_path):
    v = tmp_path / "mudo.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=480x480:r=24:d=4",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", str(v)], check=True)
    inf = estilo.analizar(v, tmp_path / "e")
    assert inf.datos["proporcion"] == "1:1" and inf.datos["audio"]["lufs_integrado"] is None
    assert inf.datos["musica"]["probable"] is False
    assert any("no tiene audio" in a for a in inf.avisos)


def test_video_inexistente_o_que_no_es_video_sale_con_1(tmp_path, capsys):
    assert cli.main(["analizar-estilo", "--video", str(tmp_path / "no.mp4"), "--salida", str(tmp_path / "e")]) == 1
    assert "Video no encontrado" in capsys.readouterr().err
    falso = tmp_path / "falso.mp4"
    falso.write_text("hola", encoding="utf-8")
    assert cli.main(["analizar-estilo", "--video", str(falso), "--salida", str(tmp_path / "e")]) == 1
    assert "No pude leer el video" in capsys.readouterr().err
