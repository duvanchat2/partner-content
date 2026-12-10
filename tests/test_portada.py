"""M5 · Portada del Reel: `python -m app.cli portada` con videos sinteticos de 9:16."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

from app import cli
from app.render import portada

pytestmark = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="requiere FFmpeg")


def _video(path: Path, filtro: str, dur: float = 4) -> Path:
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s=1080x1920:r=30:d={dur}",
                    "-f", "lavfi", "-i", f"color=c=0x404040:s=1080x1920:r=30:d={dur}",
                    "-filter_complex", filtro, "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(path)],
                   check=True)
    return path


def _medidas(jpg: Path) -> tuple[int, int]:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "json", str(jpg)],
                         capture_output=True, text=True).stdout
    s = json.loads(out)["streams"][0]
    return s["width"], s["height"]


# detalle solo en el centro (lo que la cuadricula deja), arriba y abajo gris liso
CENTRO = "[0:v]crop=1080:1200:0:360[c];[1:v][c]overlay=0:360[v]"


def test_portada_escribe_1080x1920_y_la_cuadricula_360x480(tmp_path, capsys):
    v = _video(tmp_path / "v.mp4", CENTRO)
    out = tmp_path / "portada.jpg"
    assert cli.main(["portada", "--video", str(v), "--salida", str(out)]) == 0
    texto = capsys.readouterr().out
    grid = tmp_path / "portada_grid.jpg"
    assert _medidas(out) == (1080, 1920) and _medidas(grid) == (360, 480)
    seg = float(texto.split("segundo ")[1].split(" ")[0])
    assert 0 <= seg < 3
    assert "aviso" not in texto  # nada importante fuera del recorte


def test_grid_en_otra_ruta_y_video_horizontal_se_encuadra(tmp_path):
    v = tmp_path / "h.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=1280x720:r=30:d=2",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", str(v)], check=True)
    p = portada.generar(v, tmp_path / "a" / "p.jpg", tmp_path / "b" / "g.jpg")
    assert _medidas(p.salida) == (1080, 1920) and _medidas(p.grid) == (360, 480)


def test_elige_el_fotograma_mas_nitido(tmp_path):
    # el primer segundo y medio esta desenfocado; despues, nitido
    v = _video(tmp_path / "v.mp4", "[0:v]boxblur=25:enable='lt(t,1.5)'[b];[1:v][b]overlay=0:0[v]")
    p = portada.generar(v, tmp_path / "p.jpg")
    assert 1.5 <= p.segundo < 3, p.segundo


def test_con_transcripcion_elige_cuando_el_gancho_esta_en_pantalla(tmp_path, capsys):
    v = _video(tmp_path / "v.mp4", CENTRO)
    t = tmp_path / "t.json"
    t.write_text(json.dumps({"words": [{"word": "Mira", "start": 2.0, "end": 2.3},
                                       {"word": "esto.", "start": 2.3, "end": 2.6}]}), encoding="utf-8")
    assert cli.main(["portada", "--video", str(v), "--salida", str(tmp_path / "p.jpg"), "--transcripcion", str(t)]) == 0
    texto = capsys.readouterr().out
    seg = float(texto.split("segundo ")[1].split(" ")[0])
    assert 2.2 <= seg <= 2.9 and "texto del gancho" in texto


def test_avisa_si_algo_importante_queda_fuera_del_recorte(tmp_path, capsys):
    # detalle (como un texto) en los 200 px de abajo, que la cuadricula 3:4 recorta
    v = _video(tmp_path / "v.mp4", "[0:v]crop=1080:200:0:0[c];[1:v][c]overlay=0:1720[v]")
    assert cli.main(["portada", "--video", str(v), "--salida", str(tmp_path / "p.jpg")]) == 0
    assert "aviso: hay algo importante (texto o cara) en la franja de abajo" in capsys.readouterr().out


def test_video_negro_o_inexistente_da_error_claro(tmp_path, capsys):
    v = tmp_path / "negro.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=black:s=1080x1920:d=2",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", str(v)], check=True)
    assert cli.main(["portada", "--video", str(v), "--salida", str(tmp_path / "p.jpg")]) == 1
    assert "casi negros" in capsys.readouterr().err
    assert cli.main(["portada", "--video", str(tmp_path / "no.mp4"), "--salida", str(tmp_path / "p.jpg")]) == 1
    assert "no encontrado" in capsys.readouterr().err


def test_un_fondo_cargado_parejo_no_da_aviso(tmp_path, capsys):
    v = _video(tmp_path / "v.mp4", "[0:v]null[v]")  # detalle en toda la imagen, no solo en las franjas
    assert cli.main(["portada", "--video", str(v), "--salida", str(tmp_path / "p.jpg")]) == 0
    assert "aviso" not in capsys.readouterr().out
