"""0.3.46 · Region del video (pantalla dividida): recortar la zona elegida, con dos ajustes, y de verdad en FFmpeg."""
import subprocess
from pathlib import Path

import numpy as np
import pytest
from pydantic import ValidationError

from app.render import graph
from app.render.receta import Receta
from app.templates.loader import load_template

RAIZ = Path(__file__).resolve().parent.parent
TPL = load_template("demo", RAIZ / "templates")


def _receta(**region):
    return Receta(keep=[(0.0, 1.0)], **({"region": region} if region else {}))


def test_sin_region_el_filtro_de_video_es_el_de_siempre():
    s = graph.construir_video([(0.0, 1.0)], _receta(), TPL, 1.0, [], None, None)
    assert "region" not in s and "[vc]trim=duration=1.000,crop=ih*" in s and "[vr]" not in s


def test_region_validaciones():
    Receta(keep=[(0, 1)], region={"y0": 0.5})                      # la mitad de abajo
    for malo in ({"y0": 0.5, "y1": 0.5}, {"x0": 0.9, "x1": 0.95}, {"y0": 0.9, "y1": 1}, {"ajuste": "otro"}, {"x1": 1.2}):
        with pytest.raises(ValidationError):
            Receta(keep=[(0, 1)], region=malo)


def test_la_region_entra_antes_del_recorte_y_reemplaza_al_recorte_horizontal():
    for ajuste in ("llenar", "centrar"):
        s = graph.construir_video([(0.0, 1.0)], _receta(y0=0.5, ajuste=ajuste), TPL, 1.0, [], None, None)
        assert "[vr]" in s and "[vr]trim=duration=1.000,scale=" in s, s
        assert "crop=iw*1:ih*0.5:iw*0:ih*0.5" in s


def test_la_ampliacion_avisa_cuanto_se_agranda():
    f = TPL.formato   # 1080x1920
    assert graph.ampliacion(_receta(), f, 1080, 1920) == pytest.approx(1.0)
    # mitad de abajo de un 1080x1920: llenar = franja de 540 px de ancho -> el doble; centrar = 1080 a lo ancho -> 1
    assert graph.ampliacion(_receta(y0=0.5, ajuste="llenar"), f, 1080, 1920) == pytest.approx(2.0)
    assert graph.ampliacion(_receta(y0=0.5, ajuste="centrar"), f, 1080, 1920) == pytest.approx(1.0)


def _video_partido(tmp_path: Path) -> Path:
    """1080x1920: arriba ROJO (el documento), abajo VERDE (la persona), con un cuadro blanco en el centro de abajo."""
    v = tmp_path / "partido.mp4"
    r = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-y",
         "-f", "lavfi", "-i", "color=c=red:s=1080x960:d=1:r=30",
         "-f", "lavfi", "-i", "color=c=green:s=1080x960:d=1:r=30",
         "-filter_complex", "[0:v][1:v]vstack=2,drawbox=x=440:y=1300:w=200:h=200:color=white:t=fill[v]",
         "-map", "[v]", "-pix_fmt", "yuv420p", str(v)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return v


def _fotograma(tmp_path: Path, script: str, video: Path) -> np.ndarray:
    sc = tmp_path / "g.txt"
    sc.write_text(script, encoding="utf-8")
    out = tmp_path / "f.raw"
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(video), "-filter_complex_script", str(sc),
                        "-map", "[v]", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", str(out)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr + "\n" + script
    return np.frombuffer(out.read_bytes(), dtype=np.uint8).reshape(TPL.formato.alto, TPL.formato.ancho, 3)


@pytest.mark.parametrize("ajuste", ["llenar", "centrar"])
def test_en_ffmpeg_el_documento_de_arriba_no_sale_en_el_clip(tmp_path, ajuste):
    """Lo importante: lo rojo (el documento) no aparece NUNCA en el fotograma final, con ninguno de los dos ajustes."""
    video = _video_partido(tmp_path)
    script = graph.construir_video([(0.0, 1.0)], _receta(y0=0.5, ajuste=ajuste), TPL, 1.0, [], None, None)
    img = _fotograma(tmp_path, script, video)
    rojo = (img[:, :, 0] > 150) & (img[:, :, 1] < 80) & (img[:, :, 2] < 80)
    assert rojo.sum() == 0, f"se ve el documento (rojo) en {rojo.sum()} px con el ajuste {ajuste}"
    verde = (img[:, :, 1] > 100) & (img[:, :, 0] < 80)
    assert verde.sum() > 0.3 * img.shape[0] * img.shape[1]


def test_en_ffmpeg_centrar_deja_la_zona_a_lo_ancho_y_llenar_la_agranda(tmp_path):
    video = _video_partido(tmp_path)
    for ajuste, esperado_blanco in (("centrar", 200), ("llenar", 400)):
        script = graph.construir_video([(0.0, 1.0)], _receta(y0=0.5, ajuste=ajuste), TPL, 1.0, [], None, None)
        img = _fotograma(tmp_path, script, video)
        blanco = (img.min(axis=2) > 200)
        cols = np.where(blanco.any(axis=0))[0]
        ancho_blanco = cols.max() - cols.min() + 1
        assert abs(ancho_blanco - esperado_blanco) < 12, (ajuste, ancho_blanco)   # 200 px sin agrandar, 400 px al doble
