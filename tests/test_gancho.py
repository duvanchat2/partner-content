"""0.3.35 · gancho: texto grande en los primeros segundos con una palabra en color de acento."""
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pytest
import yaml

from app import cli
from app.render import subs
from app.render.receta import Receta
from app.render.service import Renderer
from app.templates.loader import load_template

RAIZ = Path(__file__).resolve().parent.parent
TPL = load_template("demo", RAIZ / "templates")
G = TPL.gancho.model_copy(update={"activo": True, "color_acento": "#FF0000"})
PALABRAS = [("Esto", 0.3, 0.5), ("es", 0.5, 0.6), ("lo", 0.6, 0.7), ("importante", 0.7, 1.2), ("hoy.", 1.2, 1.5),
            ("Después", 4.0, 4.4), ("sigue.", 4.4, 4.8)]


def _receta(**kw) -> Receta:
    return Receta(piezas=[[0, 6]], **kw)


def test_sin_texto_en_la_receta_toma_las_primeras_palabras_y_resalta_la_mas_larga():
    ws, idx, avisos = subs.texto_gancho(_receta(), PALABRAS, [(0, 6)], 4)
    assert ws == ["Esto", "es", "lo", "importante"] and idx == 3 and avisos == []
    ws, idx, _ = subs.texto_gancho(_receta(), PALABRAS, [(0, 6)], 5)
    assert ws == ["Esto", "es", "lo", "importante", "hoy."]
    ws, _, _ = subs.texto_gancho(_receta(), PALABRAS, [(0.7, 6)], 3)  # solo cuenta lo que queda en el clip
    assert ws == ["importante", "hoy.", "Después"]


def test_texto_de_la_receta_con_resaltar_y_avisos():
    ws, idx, avisos = subs.texto_gancho(_receta(gancho={"texto": "¡Nadie te dice ESTO!", "resaltar": "esto"}),
                                        PALABRAS, [(0, 6)], 4)
    assert ws == ["¡Nadie", "te", "dice", "ESTO!"] and idx == 3 and avisos == []
    ws, idx, avisos = subs.texto_gancho(_receta(gancho={"texto": "uno dos tres cuatro cinco seis", "resaltar": "x"}),
                                        PALABRAS, [(0, 6)], 4)
    assert ws == ["uno", "dos", "tres", "cuatro"] and idx is None
    assert any("6 palabras" in a for a in avisos) and any("«x» no esta" in a for a in avisos)
    with pytest.raises(ValueError):
        _receta(gancho={"texto": ""})
    with pytest.raises(ValueError):
        _receta(gancho={"texto": "hola", "formato": "x"})


def test_el_texto_del_gancho_es_dato_y_solo_la_palabra_resaltada_lleva_color():
    texto, avisos = subs.texto_ass_gancho(["{\\b1}hola", "mundo\\N"], 1, G.model_copy(update={"tamano": 60}),
                                          TPL.subtitulos, 1080)
    assert texto == "｛＼b1｝hola {\\c&H0000FF&}mundo＼N{\\r}" and avisos == []


def test_un_gancho_ancho_se_parte_en_dos_lineas_y_avisa_si_ni_asi_cabe():
    texto, avisos = subs.texto_ass_gancho(["Nadie", "te", "cuenta", "esto"], None, G, TPL.subtitulos, 1080)
    assert texto.count("\\N") == 1 and avisos == []
    _, avisos = subs.texto_ass_gancho(["Superextraordinariamente", "largo"], None, G, TPL.subtitulos, 1080)
    assert avisos and "no caber" in avisos[0]


def test_los_subtitulos_empiezan_cuando_termina_el_gancho():
    items = [("a", 0.2, 1.0), ("b", 1.0, 2.9), ("c", 2.5, 4.0), ("d", 4.0, 5.0)]
    assert subs.despues_del_gancho(items, 3.0) == [("c", 3.0, 4.0), ("d", 4.0, 5.0)]


def test_el_ass_sin_gancho_es_igual_que_antes_y_con_gancho_lleva_su_estilo():
    items = [("Hola", 3.2, 4.0)]
    assert subs.generar_ass(items, TPL.subtitulos, 1080, 1920) == subs.generar_ass(items, TPL.subtitulos, 1080, 1920,
                                                                                   None, None)
    ass = subs.generar_ass(items, TPL.subtitulos, 1080, 1920, None, (G, "HOLA", 3.0))
    assert "Style: Gancho,TeXGyreHeros,110," in ass and ",5,90,90,460,1" in ass
    assert "Dialogue: 1,0:00:00.00,0:00:03.00,Gancho,,0,0,0,,HOLA" in ass and "Dialogue: 0,0:00:03.20" in ass


# ---------- de punta a punta ----------
pytestmark_ffmpeg = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="requiere FFmpeg")


def _video(path: Path) -> Path:
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=640x1138:r=30:d=6",
                    "-f", "lavfi", "-i", "sine=f=220:d=6", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", str(path)], check=True)
    return path


def _plantilla(tmp: Path, activo: bool | None) -> Path:
    """Copia de demo con el gancho prendido, apagado o sin la seccion (None)."""
    d = yaml.safe_load((RAIZ / "templates" / "demo.yaml").read_text(encoding="utf-8"))
    if activo is None:
        del d["gancho"]
    else:
        d["gancho"].update(activo=activo, color_acento="#FF0000")
    p = tmp / f"plantilla-{activo}.yaml"
    p.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    return p


def _rojos(mp4: Path, t: float) -> int:
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", str(mp4), "-frames:v", "1",
                          "-vf", "scale=270:480", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    px = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 3).astype(int)
    return int(((px[:, 0] > 180) & (px[:, 1] < 80) & (px[:, 2] < 80)).sum())


@pytestmark_ffmpeg
def test_render_con_gancho_dibuja_la_palabra_en_rojo_y_apagado_no_cambia_nada(tmp_path, monkeypatch):
    monkeypatch.delenv("TEMPLATES_DIR", raising=False)
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    v = _video(tmp_path / "v.mp4")
    palabras = [{"word": w, "start": s, "end": e} for w, s, e in PALABRAS]
    receta = _receta(gancho={"texto": "Nadie te cuenta esto", "resaltar": "cuenta"})
    r = Renderer(cli.ajustes(), None)

    res = r.render(v, receta, _plantilla(tmp_path, True), palabras, job=tmp_path / "j1")
    ass = (tmp_path / "j1" / "subs.ass").read_text(encoding="utf-8")
    assert "Gancho,,0,0,0,,Nadie te\\N{\\c&H0000FF&}cuenta{\\r} esto" in ass  # no cabe en una linea: dos
    assert "Esto es lo" not in ass and "Después sigue." in ass  # el primer bloque lo tapa el gancho
    assert _rojos(res.mp4, 1.0) > 50 and _rojos(res.mp4, 4.5) == 0

    off = r.render(v, receta, _plantilla(tmp_path, False), palabras, job=tmp_path / "j2")
    ass_off = (tmp_path / "j2" / "subs.ass").read_text(encoding="utf-8")
    assert "Gancho" not in ass_off and "Esto es lo" in ass_off
    assert any("plantilla lo tiene apagado" in a for a in off.advertencias)
    assert _rojos(off.mp4, 1.0) == 0
    # apagado = exactamente el .ass de una plantilla sin la seccion gancho (la de siempre)
    sin = r.render(v, _receta(), _plantilla(tmp_path, None), palabras, job=tmp_path / "j3")
    assert (tmp_path / "j3" / "subs.ass").read_text(encoding="utf-8") == ass_off and sin.advertencias == []


def test_un_gancho_activo_demasiado_grande_se_rechaza_y_apagado_no_importa():
    from app.templates.schema import Template
    d = TPL.model_dump()
    d["formato"].update(ancho=320, alto=240)
    d["subtitulos"].update(margen_vertical=20, tamano=20)
    Template.model_validate(d)  # apagado: un lienzo chico sigue valiendo
    d["gancho"]["activo"] = True
    with pytest.raises(ValueError, match="gancho.tamano"):
        Template.model_validate(d)
