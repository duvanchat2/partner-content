"""0.3.43 · Subtitulos animados con Remotion: opcionales, con respaldo a los de siempre."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

from app import cli
from app.render import graph, remotion, subs
from app.render.receta import Receta
from app.render.service import Renderer
from app.templates import describir, validar_estilo
from app.templates.loader import TemplateError, load_template_file

RAIZ = Path(__file__).resolve().parent.parent
TPL_DIR = RAIZ / "templates"
HAY_REMOTION = remotion.disponible()[0]


def _plantilla(tmp_path, **sub):
    d = yaml.safe_load((TPL_DIR / "demo.yaml").read_text(encoding="utf-8"))
    d["subtitulos"].update(sub)
    p = tmp_path / "estilo.yaml"
    p.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    return p


REMOTION = {"motor": "remotion", "color_resaltado": "#FFD400", "animacion": "rebote"}


def test_la_base_no_cambia_ni_pide_remotion():
    t = load_template_file(TPL_DIR / "demo.yaml")
    assert t.subtitulos.motor is None and t.subtitulos.color_resaltado is None


def test_rebote_y_resaltado_solo_con_remotion(tmp_path):
    with pytest.raises(TemplateError, match="solo funcionan con subtitulos.motor: remotion"):
        load_template_file(_plantilla(tmp_path, animacion="rebote"))
    with pytest.raises(TemplateError, match="solo funcionan"):
        load_template_file(_plantilla(tmp_path, color_resaltado="#FFD400"))
    assert load_template_file(_plantilla(tmp_path, **REMOTION)).subtitulos.motor == "remotion"
    with pytest.raises(TemplateError):
        load_template_file(_plantilla(tmp_path, motor="remotion", color_resaltado="amarillo"))


def test_paginas_cada_palabra_dura_hasta_la_siguiente():
    bloques = [("Lo primero que", 1.0, 3.0, [("Lo", 1.0, 1.3), ("primero", 1.5, 2.0), ("que", 2.2, 2.6)])]
    p = remotion.paginas(bloques)
    assert p == [{"inicio": 1.0, "fin": 3.0, "palabras": [
        {"texto": "Lo", "inicio": 1.0, "fin": 1.5}, {"texto": "primero", "inicio": 1.5, "fin": 2.2},
        {"texto": "que", "inicio": 2.2, "fin": 3.0}]}]
    assert remotion.paginas([("x", 2.0, 2.0, [("x", 2.0, 2.0)]), ("", 0, 1, [])]) == []


def test_bloques_palabras_coincide_con_bloques():
    words = [("Hola", 0.0, 0.4), ("amigos", 0.5, 1.0), ("de", 1.1, 1.2), ("Remotion.", 1.3, 2.0)]
    rec = Receta(keep=[(0.0, 2.2)])
    a = subs.bloques(words, [(0.0, 2.2)], [(0.0, 2.2)], rec, 22)
    b = subs.bloques_palabras(words, [(0.0, 2.2)], [(0.0, 2.2)], rec, 22)
    assert a == [(t, x, y) for t, x, y, _ in b]
    assert [w[0] for w in b[0][3]] == b[0][0].split()


def test_una_correccion_que_cambia_el_numero_de_palabras_se_reparte_parejo():
    words = [("Hola", 0.0, 0.5), ("amigos.", 0.5, 1.0)]
    rec = Receta(keep=[(0.0, 1.2)], fix={"Hola": "Buen dia"})
    (texto, _t0, _t1, pal), = subs.bloques_palabras(words, [(0.0, 1.2)], [(0.0, 1.2)], rec, 22)
    assert texto == "Buen dia amigos." and [w[0] for w in pal] == ["Buen", "dia", "amigos."]
    assert pal[0][1] == 0.0 and abs(pal[-1][2] - 1.0) < 1e-6


def test_el_grafo_pega_la_capa_encima_de_todo_y_sin_capa_queda_igual(tmp_path):
    t = load_template_file(_plantilla(tmp_path, **REMOTION))
    rec = Receta(keep=[(0.0, 5.0)])
    sin = graph.construir_video([(0.0, 5.0)], rec, t, 5.0, [], None, None, None)
    con = graph.construir_video([(0.0, 5.0)], rec, t, 5.0, [], None, None, None, True)
    assert "overlay" not in sin and sin.rstrip().endswith("[v]")
    assert "[gs][2:v]overlay=0:0" in con and con.rstrip().endswith("[v]")
    assert graph.construir_video([(0.0, 5.0)], rec, t, 5.0, [], None, None, None, False) == sin
    cmd = graph.comando_video("v.mp4", "a.wav", "s.txt", "o.mp4", t, None, ("seq/element-%03d.png", 30.0))
    assert cmd[cmd.index("-framerate") + 1] == "30" and "seq/element-%03d.png" in cmd


def test_validar_estilo_revisa_el_color_resaltado_y_avisa_si_falta_remotion(tmp_path, monkeypatch):
    monkeypatch.setattr(remotion, "disponible", lambda: (False, "no esta instalado Node.js"))
    r = validar_estilo.validar(_plantilla(tmp_path, **{**REMOTION, "color_resaltado": "#1E2A6B"}), TPL_DIR, "demo")
    assert any("palabra resaltada" in e for e in r["errores"]), r  # azul oscuro sobre fondo oscuro
    r = validar_estilo.validar(_plantilla(tmp_path, **REMOTION), TPL_DIR, "demo")
    assert r["valida"], r
    assert any("Remotion" in a and "Node" in a for a in r["avisos"]), r


def test_describir_dice_lo_que_tiene_de_verdad(tmp_path):
    d = describir.describir(_plantilla(tmp_path, **REMOTION, mayusculas=True, palabras_por_bloque=3))
    assert "animados" in d["texto"] and "amarillo" in d["texto"] and "rebote" in d["texto"]
    base = describir.describir(_plantilla(tmp_path))
    assert "animados" not in base["texto"] and "no se resalta una palabra" in base["texto"]


def test_comando_remotion_estado(capsys, monkeypatch):
    monkeypatch.setattr(remotion, "disponible", lambda: (False, "falta instalar"))
    assert cli.main(["remotion-estado"]) == 1
    assert json.loads(capsys.readouterr().out)["motivo"] == "falta instalar"
    monkeypatch.setattr(remotion, "disponible", lambda: (True, ""))
    assert cli.main(["remotion-estado"]) == 0


def test_disponible_sin_node(monkeypatch):
    monkeypatch.setattr(shutil, "which", lambda _n: None)
    assert remotion.disponible() == (False, "no esta instalado Node.js")


# ---------- el render ----------
def _video(path: Path, dur=6):
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc=s=360x640:d={dur}:r=30",
                    "-f", "lavfi", "-i", f"sine=frequency=300:d={dur}", "-shortest", "-pix_fmt", "yuv420p",
                    "-c:v", "libx264", "-c:a", "aac", str(path)], check=True)


PALABRAS = [[w, round(0.3 + i * 0.5, 2), round(0.7 + i * 0.5, 2)]
            for i, w in enumerate("Esto es una prueba de subtitulos animados.".split())]


def _renderizar(settings, tmp_path, **sub):
    shutil.copytree(TPL_DIR, settings.templates_dir)
    video = settings.media_dir / "v.mp4"
    _video(video)
    return Renderer(settings, lambda _v: {"words": PALABRAS}).render(
        video, Receta(piezas=[[0.0, 4.5]], nombre="prueba"), _plantilla(tmp_path, **sub), palabras=PALABRAS)


needs_ffmpeg = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="falta ffmpeg")


@needs_ffmpeg
def test_sin_remotion_instalado_el_clip_sale_con_los_subtitulos_de_siempre(tmp_path, monkeypatch, settings):
    monkeypatch.setattr(remotion, "disponible", lambda: (False, "no esta instalado Node.js"))
    res = _renderizar(settings, tmp_path, **REMOTION)
    assert res.mp4.exists() and res.mp4.stat().st_size > 10_000
    assert any("subtitulos animados" in a and "de siempre" in a for a in res.advertencias), res.advertencias
    assert "remotion_s" not in res.segundos
    assert res.pistas["subtitulos"], "la plataforma sigue viendo los subtitulos en el editor"


@needs_ffmpeg
def test_un_fallo_de_remotion_no_detiene_el_clip(tmp_path, monkeypatch, settings):
    monkeypatch.setattr(remotion, "disponible", lambda: (True, ""))
    monkeypatch.setattr(remotion, "renderizar", lambda *a, **k: (_ for _ in ()).throw(
        remotion.RemotionNoDisponible("no pudo dibujar los subtitulos")))
    res = _renderizar(settings, tmp_path, **REMOTION)
    assert res.mp4.exists()
    assert any("no pudo dibujar" in a for a in res.advertencias), res.advertencias


@needs_ffmpeg
@pytest.mark.skipif(not HAY_REMOTION, reason="Remotion no esta instalado (npm install en app/remotion)")
def test_con_remotion_la_capa_se_dibuja_y_el_clip_dura_lo_mismo(tmp_path, settings):
    res = _renderizar(settings, tmp_path, **REMOTION, mayusculas=True, palabras_por_bloque=3)
    assert "remotion_s" in res.segundos and not any("de siempre" in a for a in res.advertencias), res.advertencias
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(res.mp4)], capture_output=True, text=True).stdout.strip())
    assert abs(dur - 4.5) < 0.15, dur
    # la capa deja pixeles de color amarillo (la palabra resaltada) que el clip base no tiene
    frame = tmp_path / "f.png"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "1.2", "-i", str(res.mp4), "-frames:v", "1",
                    "-vf", "crop=iw:ih*0.3:0:ih*0.55,scale=36:-1", "-pix_fmt", "rgb24", "-f", "rawvideo", str(frame)], check=True)
    px = frame.read_bytes()
    amarillos = sum(1 for i in range(0, len(px) - 2, 3) if px[i] > 200 and px[i + 1] > 170 and px[i + 2] < 90)
    assert amarillos > 3, amarillos
