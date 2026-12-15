"""0.3.35 · plantilla-desde-estilo: informe + observaciones del Editor -> plantilla valida."""
import json
from pathlib import Path

import pytest
import yaml

from app import cli
from app.render import subs
from app.templates import estilo
from app.templates.loader import load_template, load_template_file

RAIZ = Path(__file__).resolve().parent.parent
TDIR = RAIZ / "templates"

INFORME = {"video": "ref.mp4", "ancho": 1080, "alto": 1350, "proporcion": "4:5", "fps": 29.97, "duracion_s": 40,
           "ritmo": {"cortes": 30, "cortes_por_minuto": 45, "plano_medio_s": 1.3},
           "audio": {"lufs_integrado": -9.4, "pico_dbtp": -0.3}, "musica": {"probable": True, "confianza": "alta"}}

OBS = {
    "nombre": "Estilo Marca",
    "subtitulos": {"posicion": "centro", "tamano": "grande", "color_texto": "#ffee00", "color_borde": "#101010",
                   "mayusculas": True, "palabras_por_bloque": 2, "resaltado": {"color": "#FF3366"}},
    "zoom": True,
    "gancho": {"activo": True, "palabras_max": 4, "duracion_s": 3, "tamano": "grande", "posicion": "arriba"},
}


def _escribir(tmp: Path, nombre: str, datos) -> Path:
    p = tmp / nombre
    p.write_text(json.dumps(datos), encoding="utf-8")
    return p


def test_aplica_formato_ritmo_audio_y_observaciones():
    d, cambios, avisos = estilo.generar(INFORME, OBS, "demo", TDIR)
    assert d["nombre"] == "estilo-marca"
    assert (d["formato"]["ancho"], d["formato"]["alto"], d["formato"]["fps"]) == (1080, 1350, 30)
    assert d["cortes"]["regla_defecto"] == "v1"           # planos de 1,3 s: pausas cortas
    assert d["audio"]["objetivo_lufs"] == -12               # -9,4 medido, acotado a -16...-12
    s = d["subtitulos"]
    assert s["alineacion"] == 5 and s["tamano"] == round(0.045 * 1350)
    assert (s["color_texto"], s["color_borde"], s["mayusculas"], s["palabras_por_bloque"]) == ("#FFEE00", "#101010",
                                                                                                True, 2)
    g = d["gancho"]
    assert g["activo"] is True and g["posicion"] == "arriba" and g["color_acento"] == "#FF3366"  # del resaltado
    assert "zooms" in d["descripcion"]
    assert any("zoom" in a for a in avisos) and any("resaltado" in a for a in avisos)
    assert any("musica" in c for c in cambios)


def test_datos_malos_quedan_como_la_base_y_se_avisa():
    obs = {"subtitulos": {"tamano": "enorme", "color_texto": "amarillo", "palabras_por_bloque": 4, "posicion": "lado",
                          "inventado": 1},
           "gancho": {"activo": "si", "palabras_max": 9, "color_acento": "#12", "duracion_s": 3.5},
           "otra": 1}
    inf = {**INFORME, "proporcion": "21:9", "fps": "rapido", "audio": {}, "ritmo": {"plano_medio_s": 8}}
    d, _, avisos = estilo.generar(inf, obs, "demo", TDIR)
    base = load_template("demo", TDIR)
    s = d["subtitulos"]
    assert (d["formato"]["ancho"], d["formato"]["alto"], d["formato"]["fps"]) == (1080, 1920, 30)
    assert (s["tamano"], s["color_texto"], s["alineacion"]) == (66, "#FFFFFF", 2)
    assert s.get("palabras_por_bloque") is None and d["cortes"]["regla_defecto"] == "respiro"
    assert d["audio"]["objetivo_lufs"] == base.audio.objetivo_lufs
    assert d["gancho"]["activo"] is False and d["gancho"]["palabras_max"] == 4 and d["gancho"]["duracion_s"] == 3.5
    texto = "\n".join(avisos)
    for campo in ("subtitulos.tamano «enorme»", "subtitulos.color_texto «amarillo»", "palabras_por_bloque «4»",
                  "subtitulos.posicion «lado»", "subtitulos.inventado", "gancho.activo «si»", "gancho.palabras_max «9»",
                  "gancho.color_acento «#12»", "observaciones.otra", "informe.proporcion «21:9»", "informe.fps"):
        assert campo in texto, campo


def test_un_dato_que_no_cabe_en_el_esquema_tampoco_rompe_la_plantilla(tmp_path):
    # subtitulos centrados con una zona segura que tapa el centro: el esquema lo rechaza -> queda la base
    base = yaml.safe_load((TDIR / "demo.yaml").read_text(encoding="utf-8"))
    base["subtitulos"]["zona_segura"] = {"arriba": 1000, "abajo": 300, "izquierda": 60, "derecha": 60}
    tdir = tmp_path
    (tdir / "demo.yaml").write_text(yaml.safe_dump(base), encoding="utf-8")
    d, _, avisos = estilo.generar({"proporcion": "9:16", "fps": 30}, {"subtitulos": {"posicion": "centro"}}, "demo",
                                  tdir)
    assert d["subtitulos"]["alineacion"] == 2
    assert any("subtitulos.alineacion «5» no cabe" in a for a in avisos)


def test_cambiar_de_formato_escala_el_texto_y_los_margenes():
    d, _, _ = estilo.generar({**INFORME, "proporcion": "16:9"}, {}, "demo", TDIR)
    s = d["subtitulos"]
    assert (d["formato"]["ancho"], d["formato"]["alto"]) == (1920, 1080)
    assert s["tamano"] == 66 and s["margen_vertical"] == round(460 * 1080 / 1920)


def test_cli_escribe_una_plantilla_que_se_carga_y_avisa(tmp_path, capsys):
    out = tmp_path / "estilo" / "propuesta-1.yaml"
    code = cli.main(["plantilla-desde-estilo", "--informe", str(_escribir(tmp_path, "i.json", INFORME)),
                     "--observaciones", str(_escribir(tmp_path, "o.json", OBS)), "--base", "demo",
                     "--salida", str(out)])
    texto = capsys.readouterr().out
    assert code == 0, texto
    tpl = load_template_file(out)
    assert tpl.nombre == "estilo-marca" and tpl.gancho.activo and tpl.subtitulos.mayusculas
    assert "aviso: zoom" in texto and "Plantilla 'estilo-marca'" in texto
    assert out.read_text(encoding="utf-8").startswith("# Plantilla creada por plantilla-desde-estilo")


def test_cli_errores_claros(tmp_path, capsys):
    i = _escribir(tmp_path, "i.json", INFORME)
    assert cli.main(["plantilla-desde-estilo", "--informe", str(tmp_path / "no.json"), "--salida",
                     str(tmp_path / "p.yaml")]) == 1
    assert "Informe no encontrado" in capsys.readouterr().err
    assert cli.main(["plantilla-desde-estilo", "--informe", str(i), "--base", "noexiste", "--salida",
                     str(tmp_path / "p.yaml")]) == 1
    assert "no encontrada" in capsys.readouterr().err
    lista = _escribir(tmp_path, "o.json", [1, 2])
    assert cli.main(["plantilla-desde-estilo", "--informe", str(i), "--observaciones", str(lista), "--salida",
                     str(tmp_path / "p.yaml")]) == 1
    assert "observaciones deben ser un objeto" in capsys.readouterr().err
    assert not (tmp_path / "p.yaml").exists()


def test_mayusculas_en_el_ass_y_sin_la_opcion_igual_que_antes():
    tpl = load_template("demo", TDIR)
    items = [("Hola {mundo}", 0, 1)]
    normal = subs.generar_ass(items, tpl.subtitulos, 1080, 1920)
    assert "Hola ｛mundo｝" in normal
    may = subs.generar_ass(items, tpl.subtitulos.model_copy(update={"mayusculas": True}), 1080, 1920)
    assert "HOLA ｛MUNDO｝" in may


def test_las_plantillas_reales_traen_el_gancho_apagado():
    for n in ("demo", "kenny"):
        tpl = load_template(n, TDIR)
        assert tpl.gancho is not None and tpl.gancho.activo is False


def test_altura_con_subtitulos_al_centro_se_avisa(tmp_path):
    """posicion centro + altura: el motor ignora la altura, y el Editor tiene que saberlo."""
    _, _, avisos = estilo.generar({"proporcion": "9:16", "fps": 30},
                                  {"subtitulos": {"posicion": "centro", "altura": 0.38}}, "demo", TDIR)
    assert any("subtitulos.altura" in a and "al centro" in a for a in avisos), avisos
    _, _, avisos = estilo.generar({"proporcion": "9:16", "fps": 30},
                                  {"subtitulos": {"posicion": "abajo", "altura": 0.38}}, "demo", TDIR)
    assert not any("al centro" in a for a in avisos), avisos
