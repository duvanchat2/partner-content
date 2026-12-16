"""0.3.48 · Subtitulos animados con HyperFrames: opcionales, con respaldo a los de siempre."""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

from app import cli
from app.render import hyperframes, remotion
from app.render.receta import Receta
from app.render.service import Renderer
from app.templates import describir, validar_estilo
from app.templates.loader import TemplateError, load_template_file

RAIZ = Path(__file__).resolve().parent.parent
TPL_DIR = RAIZ / "templates"
HAY_HF = hyperframes.disponible()[0]


def _plantilla(tmp_path, **sub):
    d = yaml.safe_load((TPL_DIR / "demo.yaml").read_text(encoding="utf-8"))
    d["subtitulos"].update(sub)
    p = tmp_path / "estilo.yaml"
    p.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    return p


HF = {"motor": "hyperframes", "color_resaltado": "#FFD400", "animacion": "rebote"}


def _props(**e):
    estilo = {"tamano": 86, "color_texto": "#FFFFFF", "color_resaltado": "#FFD400", "color_borde": "#000000",
              "grosor_borde": 3, "sombra": 1.5, "color_sombra": "#000000", "opacidad_sombra": 0.6, "alineacion": 2,
              "margen_izq": 90, "margen_der": 90, "margen_v": 460, "mayusculas": True, "animacion": "rebote"}
    estilo.update(e)
    return {"ancho": 1080, "alto": 1920, "fps": 30, "duracion_s": 2.0,
            "fuente": {"familia": "Sans", "archivo": None}, "estilo": estilo,
            "paginas": [{"inicio": 0.2, "fin": 1.8, "palabras": [
                {"texto": "Lo", "inicio": 0.2, "fin": 0.6}, {"texto": "primero", "inicio": 0.6, "fin": 1.2},
                {"texto": "organizar.", "inicio": 1.2, "fin": 1.8}]}]}


# ---------- plantilla del cliente ----------
def test_el_motor_hyperframes_se_acepta_y_los_demas_estilos_no_cambian(tmp_path):
    assert load_template_file(_plantilla(tmp_path, **HF)).subtitulos.motor == "hyperframes"
    base = load_template_file(TPL_DIR / "demo.yaml")
    assert base.subtitulos.motor is None and base.subtitulos.color_resaltado is None


def test_rebote_y_resaltado_siguen_pidiendo_un_motor_animado(tmp_path):
    with pytest.raises(TemplateError, match="solo funcionan con subtitulos.motor: remotion o hyperframes"):
        load_template_file(_plantilla(tmp_path, animacion="rebote"))
    with pytest.raises(TemplateError):
        load_template_file(_plantilla(tmp_path, motor="libass", color_resaltado="#FFD400"))
    with pytest.raises(TemplateError):
        load_template_file(_plantilla(tmp_path, motor="hyperframes", color_resaltado="amarillo"))


# ---------- piezas del motor ----------
def test_fps_como_lo_pide_hyperframes():
    assert hyperframes._fps_arg(30) == "30" and hyperframes._fps_arg(25.0) == "25"
    assert hyperframes._fps_arg(29.97) == "30000/1001" and hyperframes._fps_arg(29.970029970029973) == "30000/1001"
    assert hyperframes._fps_arg(23.976) == "24000/1001" and hyperframes._fps_arg(59.94) == "60000/1001"
    with pytest.raises(hyperframes.HyperFramesNoDisponible):
        hyperframes._fps_arg(27.5)


def test_el_texto_del_subtitulo_no_puede_cerrar_el_script():
    malo = "</script><img src=x onerror=alert(1)> & <!-- \u2028"
    txt = hyperframes._json_para_script({"t": malo})
    assert "</" not in txt and "<!--" not in txt and "<" not in txt and ">" not in txt and "\u2028" not in txt
    assert json.loads(txt)["t"] == malo, "el JSON sigue diciendo lo mismo para quien lo lee"


def test_la_fuente_no_puede_romper_el_css():
    seguro = hyperframes._familia("A'B\"C\\D<E>{F};G")
    assert not re.search(r"['\"\\<>{};]", seguro)
    assert hyperframes._familia("'';") == "sans-serif"


@pytest.mark.skipif(not (hyperframes.PLANTILLA.is_file() and hyperframes.GSAP.is_file()),
                    reason="HyperFrames no esta instalado (npm install en app/hyperframes)")
def test_el_proyecto_se_escribe_completo_y_sin_inyeccion(tmp_path):
    p = _props()
    p["paginas"][0]["palabras"][0]["texto"] = "</script><b>x"
    fuente = tmp_path / "Mi Fuente.OTF"
    fuente.write_bytes(b"otf")
    proyecto = tmp_path / "proy"
    hyperframes.escribir_proyecto(p, proyecto, fuente)
    html = (proyecto / "index.html").read_text(encoding="utf-8")
    assert (proyecto / "assets" / "gsap.min.js").is_file() and (proyecto / "assets" / "fuente.otf").read_bytes() == b"otf"
    assert "/*__PROPS__*/" not in html and "/*__FUENTE_CSS__*/" not in html
    assert "url('assets/fuente.otf')" in html and "font-family: 'Sans'" in html
    assert html.count("</script>") == html.count("<script")  # el texto no abrio ni cerro ninguna etiqueta
    assert "const P = {" in html and "\\u003c/script\\u003e" in html


def test_sin_fuente_no_se_declara_ninguna(tmp_path):
    if not hyperframes.PLANTILLA.is_file() or not hyperframes.GSAP.is_file():
        pytest.skip("HyperFrames no esta instalado")
    hyperframes.escribir_proyecto(_props(), tmp_path / "proy", None)
    assert "@font-face" not in (tmp_path / "proy" / "index.html").read_text(encoding="utf-8")


def test_disponible_sin_node(monkeypatch):
    monkeypatch.setattr(shutil, "which", lambda _n: None)
    assert hyperframes.disponible() == (False, "no esta instalado Node.js")


def test_disponible_con_node_viejo(monkeypatch):
    monkeypatch.setattr(shutil, "which", lambda _n: "node")
    monkeypatch.setattr(hyperframes, "_version_node", lambda _n: (20, 11))
    ok, motivo = hyperframes.disponible()
    assert not ok and "22.19" in motivo
    monkeypatch.setattr(hyperframes, "_version_node", lambda _n: (22, 18))
    assert not hyperframes.disponible()[0]


def test_disponible_sin_la_carpeta_instalada(monkeypatch, tmp_path):
    monkeypatch.setattr(shutil, "which", lambda _n: "node")
    monkeypatch.setattr(hyperframes, "_version_node", lambda _n: (24, 0))
    monkeypatch.setattr(hyperframes, "BIN", tmp_path / "no-esta.mjs")
    ok, motivo = hyperframes.disponible()
    assert not ok and "npm install en app/hyperframes" in motivo


def test_la_telemetria_de_hyperframes_va_apagada():
    e = hyperframes._entorno()
    assert e["HYPERFRAMES_NO_TELEMETRY"] == "1" and e["DO_NOT_TRACK"] == "1"


# ---------- revision y descripcion ----------
def test_validar_estilo_avisa_si_falta_hyperframes_y_revisa_el_color(tmp_path, monkeypatch):
    monkeypatch.setattr(hyperframes, "disponible", lambda completo=False: (False, "no esta instalado Node.js"))
    r = validar_estilo.validar(_plantilla(tmp_path, **{**HF, "color_resaltado": "#1E2A6B"}), TPL_DIR, "demo")
    assert any("palabra resaltada" in e for e in r["errores"]), r
    r = validar_estilo.validar(_plantilla(tmp_path, **HF), TPL_DIR, "demo")
    assert r["valida"], r
    assert any("HyperFrames" in a and "Node" in a for a in r["avisos"]), r
    assert not any("Remotion" in a for a in r["avisos"])


def test_describir_nombra_la_herramienta_de_verdad(tmp_path):
    d = describir.describir(_plantilla(tmp_path, **HF, mayusculas=True, palabras_por_bloque=3))
    assert "animados" in d["texto"] and "amarillo" in d["texto"] and "rebote" in d["texto"]
    assert "HyperFrames" in d["texto"] and "Remotion" not in d["texto"]
    r = describir.describir(_plantilla(tmp_path, motor="remotion", color_resaltado="#FFD400", animacion="rebote"))
    assert "Remotion" in r["texto"] and "HyperFrames" not in r["texto"]


def test_comando_hyperframes_estado(capsys, monkeypatch):
    monkeypatch.setattr(hyperframes, "disponible", lambda completo=False: (False, "falta instalar"))
    assert cli.main(["hyperframes-estado"]) == 1
    assert json.loads(capsys.readouterr().out)["motivo"] == "falta instalar"
    monkeypatch.setattr(hyperframes, "disponible", lambda completo=False: (True, ""))
    assert cli.main(["hyperframes-estado"]) == 0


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
def test_sin_hyperframes_instalado_el_clip_sale_con_los_subtitulos_de_siempre(tmp_path, monkeypatch, settings):
    monkeypatch.setattr(hyperframes, "disponible", lambda completo=False: (False, "no esta instalado Node.js"))
    res = _renderizar(settings, tmp_path, **HF)
    assert res.mp4.exists() and res.mp4.stat().st_size > 10_000
    assert any("subtitulos animados" in a and "de siempre" in a for a in res.advertencias), res.advertencias
    assert "hyperframes_s" not in res.segundos
    assert res.pistas["subtitulos"], "la plataforma sigue viendo los subtitulos en el editor"


@needs_ffmpeg
def test_un_fallo_de_hyperframes_no_detiene_el_clip(tmp_path, monkeypatch, settings):
    monkeypatch.setattr(hyperframes, "disponible", lambda completo=False: (True, ""))
    monkeypatch.setattr(hyperframes, "renderizar", lambda *a, **k: (_ for _ in ()).throw(
        hyperframes.HyperFramesNoDisponible("no pudo dibujar los subtitulos")))
    res = _renderizar(settings, tmp_path, **HF)
    assert res.mp4.exists()
    assert any("no pudo dibujar" in a for a in res.advertencias), res.advertencias


@needs_ffmpeg
def test_remotion_sigue_igual_y_no_toca_hyperframes(tmp_path, monkeypatch, settings):
    visto = []
    monkeypatch.setattr(remotion, "disponible", lambda: (False, "no esta instalado Node.js"))
    monkeypatch.setattr(hyperframes, "renderizar", lambda *a, **k: visto.append(1))
    res = _renderizar(settings, tmp_path, motor="remotion", color_resaltado="#FFD400", animacion="rebote")
    assert res.mp4.exists() and not visto
    assert any("subtitulos animados" in a and "de siempre" in a for a in res.advertencias), res.advertencias


@needs_ffmpeg
@pytest.mark.skipif(not HAY_HF, reason="HyperFrames no esta instalado (npm install en app/hyperframes)")
def test_con_hyperframes_la_capa_se_dibuja_y_el_clip_dura_lo_mismo(tmp_path, settings):
    res = _renderizar(settings, tmp_path, **HF, mayusculas=True, palabras_por_bloque=3)
    if any("de siempre" in a for a in res.advertencias):
        pytest.skip("el navegador de HyperFrames no esta listo en este computador: " + "; ".join(res.advertencias))
    assert "hyperframes_s" in res.segundos, res.advertencias
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                str(res.mp4)], capture_output=True, text=True).stdout.strip())
    assert abs(dur - 4.5) < 0.15, dur
    frame = tmp_path / "f.png"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "1.2", "-i", str(res.mp4), "-frames:v", "1",
                    "-vf", "crop=iw:ih*0.3:0:ih*0.55,scale=36:-1", "-pix_fmt", "rgb24", "-f", "rawvideo", str(frame)], check=True)
    px = frame.read_bytes()
    amarillos = sum(1 for i in range(0, len(px) - 2, 3) if px[i] > 200 and px[i + 1] > 170 and px[i + 2] < 90)
    assert amarillos > 3, amarillos


@needs_ffmpeg
@pytest.mark.skipif(not (HAY_HF and remotion.disponible()[0]),
                    reason="hace falta HyperFrames y Remotion instalados para compararlos")
def test_hyperframes_dibuja_lo_mismo_que_remotion(tmp_path):
    """La misma capa dibujada con las dos herramientas: igual a simple vista (PSNR de cada fotograma >= 35 dB)."""
    props = _props(animacion="rebote")
    try:
        pa, na = hyperframes.renderizar(props, tmp_path / "a", None)
        pb, nb = remotion.renderizar(props, tmp_path / "b", None)
    except (hyperframes.HyperFramesNoDisponible, remotion.RemotionNoDisponible) as e:
        pytest.skip(str(e))
    assert na == nb == 60
    log = tmp_path / "psnr.log"
    fondo = "color=c=0x808080:s=1080x1920:r=30:d=2"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", fondo, "-framerate", "30", "-i", pa,
                    "-f", "lavfi", "-i", fondo, "-framerate", "30", "-i", pb, "-filter_complex",
                    f"[0][1]overlay=shortest=1,format=rgb24[a];[2][3]overlay=shortest=1,format=rgb24[b];"
                    "[a][b]psnr=stats_file=psnr.log", "-f", "null", "-"], check=True, cwd=tmp_path)  # ruta relativa: C: rompe el filtro
    valores = [float(m.group(1)) if m.group(1) != "inf" else 99.0
               for m in (re.search(r"psnr_avg:(\S+)", l) for l in log.read_text().splitlines()) if m]
    assert len(valores) == 60 and min(valores) >= 35, min(valores)
