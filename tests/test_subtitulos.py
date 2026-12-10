"""M4 · Subtitulos de 1 a 3 palabras (`palabras_por_bloque`) y zona segura (`zona_segura`)."""
import hashlib
import math
from pathlib import Path

import pytest
import yaml
from pydantic import ValidationError

from app.render import subs
from app.render.receta import Receta
from app.templates.loader import load_template
from app.templates.schema import ALTO_LINEA, Template, ZonaSegura

RAIZ = Path(__file__).resolve().parent.parent

PALABRAS = [("Bueno,", 0.0, 0.3), ("hoy", 0.3, 0.5), ("les", 0.5, 0.6), ("voy", 0.6, 0.8), ("a", 0.8, 0.9),
            ("contar", 0.9, 1.3), ("como", 1.3, 1.5), ("hice", 1.5, 1.8), ("para", 1.8, 2.0), ("vender", 2.0, 2.4),
            ("mas", 2.4, 2.6), ("de", 2.6, 2.7), ("90", 2.7, 2.9), ("%", 2.9, 3.0), ("con", 3.0, 3.2),
            ("los", 3.2, 3.3), ("videos", 3.3, 3.7), ("cortos", 3.7, 4.1), ("en", 4.1, 4.2), ("la", 4.2, 4.3),
            ("plataforma.", 4.3, 4.9), ("Es", 5.5, 5.7), ("muy", 5.7, 5.9), ("facil", 5.9, 6.3), ("y", 6.3, 6.4),
            ("rapido", 6.4, 6.9), ("si", 6.9, 7.0), ("sabes", 7.0, 7.3), ("que", 7.3, 7.4), ("hacer.", 7.4, 7.9)]
RECETA = Receta(piezas=[(0, 8)])

# Lo que daban demo y kenny antes de 0.3.34 (mismas palabras): sin las opciones nuevas no cambia nada.
ANTES = {
    "demo": ("7e150416331de63c1d7b09a25ca9ec4db9bcfe73626a95b17f69a0d810ccb6c4",
             ["Bueno, hoy les voy a contar", "como hice para vender mas", "de 90% con los videos cortos",
              "en la plataforma.", "Es muy facil y rapido si", "sabes que hacer."]),
    "kenny": ("7a5d940cb9d221e49302d272514a4756ad4139d98682c1d5c0f2dc03e6418022",
              ["Bueno, hoy les voy a contar", "como hice para vender mas de 90%",
               "con los videos cortos en la plataforma.", "Es muy facil y rapido si sabes que hacer."]),
}


def _bloques(sub, palabras=PALABRAS):
    return subs.bloques(palabras, RECETA.tramos, [(0.0, 8.0)], RECETA, sub.max_caracteres_bloque, None,
                        sub.palabras_por_bloque)


@pytest.mark.parametrize("nombre", ["demo", "kenny"])
def test_demo_y_kenny_dan_lo_mismo_que_antes_sin_las_opciones_nuevas(nombre):
    t = load_template(nombre, RAIZ / "templates")
    assert t.subtitulos.palabras_por_bloque is None and t.subtitulos.zona_segura is None
    items = _bloques(t.subtitulos)
    ass = subs.generar_ass(items, t.subtitulos, t.formato.ancho, t.formato.alto)
    huella, textos = ANTES[nombre]
    assert [x[0] for x in items] == textos
    assert hashlib.sha256(ass.encode()).hexdigest() == huella
    assert subs.avisos_zona(items, t.subtitulos, t.formato.ancho) == []


@pytest.mark.parametrize("n", [1, 2, 3])
def test_palabras_por_bloque_nunca_pasa_del_maximo_y_manda_sobre_los_caracteres(n):
    t = load_template("demo", RAIZ / "templates")
    sub = t.subtitulos.model_copy(update={"palabras_por_bloque": n, "max_caracteres_bloque": 200})
    items = _bloques(sub)
    assert all(1 <= len(texto.split()) <= n for texto, _, _ in items), items
    # no se pierde ni se repite ninguna palabra («90» + «%» es una sola)
    assert " ".join(x[0] for x in items).split() == " ".join(w for w, _, _ in PALABRAS).replace(" %", "%").split()
    if n == 3:  # con 3 palabras, ningun bloque termina en articulo o preposicion
        assert not any(x[0].split()[-1].lower() in subs.COLGANTES for x in items[:-1]), items
    assert all(t1 > t0 for _, t0, t1 in items)


def test_palabras_por_bloque_con_colgantes_seguidos_reparte_en_bloques_parejos():
    ws = [("Fui", 0.0, 0.2), ("a", 0.2, 0.3), ("la", 0.3, 0.4), ("de", 0.4, 0.5), ("los", 0.5, 0.6),
          ("que", 0.6, 0.7), ("en", 0.7, 0.8), ("casa.", 0.8, 1.2)]
    t = load_template("demo", RAIZ / "templates")
    sub = t.subtitulos.model_copy(update={"palabras_por_bloque": 3})
    items = _bloques(sub, ws)
    assert all(len(x[0].split()) <= 3 for x in items) and items[-1][0].endswith("casa.")


def _datos(nombre="demo"):
    return yaml.safe_load((RAIZ / "templates" / f"{nombre}.yaml").read_text(encoding="utf-8"))


def test_la_plantilla_acepta_las_opciones_nuevas_y_rechaza_mas_de_3_palabras():
    d = _datos()
    d["subtitulos"].update(palabras_por_bloque=3, zona_segura={"arriba": 700, "abajo": 380, "izquierda": 60,
                                                               "derecha": 60})
    t = Template.model_validate(d)
    assert t.subtitulos.palabras_por_bloque == 3 and t.subtitulos.zona_segura.arriba == 700
    d["subtitulos"]["palabras_por_bloque"] = 4
    with pytest.raises(ValidationError, match="palabras_por_bloque"):
        Template.model_validate(d)


@pytest.mark.parametrize("zona, campo, msg", [
    ({"arriba": 1000, "abajo": 900, "izquierda": 0, "derecha": 0}, "subtitulos", "no deja lugar para una linea"),
    ({"arriba": 0, "abajo": 0, "izquierda": 600, "derecha": 500}, "subtitulos", "no deja ancho libre"),
    ({"arriba": 1500, "abajo": 0, "izquierda": 0, "derecha": 0}, "subtitulos", "zona de arriba"),
    ({"arriba": 0, "abajo": 0, "izquierda": 0, "derecha": 0, "cara": 3}, "zona_segura", "Extra inputs"),
    ({"arriba": -1, "abajo": 0, "izquierda": 0, "derecha": 0}, "zona_segura", "greater than or equal"),
])
def test_una_zona_segura_imposible_se_rechaza_con_mensaje(zona, campo, msg):
    d = _datos()
    d["subtitulos"]["zona_segura"] = zona
    with pytest.raises(ValidationError, match=msg) as e:
        Template.model_validate(d)
    assert campo in str(e.value)


def test_la_zona_segura_mueve_el_subtitulo_fuera_de_sus_margenes():
    t = load_template("demo", RAIZ / "templates")  # 1080x1920, abajo al centro, margen 90 / 460
    zona = {"arriba": 1100, "abajo": 520, "izquierda": 120, "derecha": 40}
    sub = t.subtitulos.model_copy(update={"zona_segura": ZonaSegura(**zona)})
    assert subs.margenes(sub, 1920) == (120, 90, 520)            # sube sobre la zona de abajo
    assert ",2,120,90,520,1" in subs.generar_ass([("Hola", 0, 1)], sub, 1080, 1920)
    # el margen de la receta no puede llevar el subtitulo a la cara (zona de arriba)
    linea = math.ceil(sub.tamano * ALTO_LINEA)
    assert subs.margenes(sub, 1920, margen_v=1500) == (120, 90, 1920 - 1100 - linea)
    arriba = sub.model_copy(update={"alineacion": 8, "margen_vertical": 50})
    assert subs.margenes(arriba, 1920)[2] == 1100


def test_avisa_si_un_bloque_largo_se_sale_por_los_lados():
    t = load_template("demo", RAIZ / "templates")
    zona = ZonaSegura(
        arriba=0, abajo=460, izquierda=200, derecha=200)
    sub = t.subtitulos.model_copy(update={"zona_segura": zona})
    avisos = subs.avisos_zona([("una frase larguisima que no cabe en el ancho", 1.0, 2.0), ("Corta", 3, 4)],
                              sub, 1080)
    assert len(avisos) == 1 and "1 subtitulo(s)" in avisos[0] and "segundo 1.0" in avisos[0]
    assert subs.avisos_zona([("Corta", 3, 4)], sub, 1080) == []


def test_el_texto_del_cliente_no_se_interpreta_como_formato_ass():
    """Revision Codex 0.3.34: una correccion como «{\an7}» no debe mover ni cambiar el subtitulo."""
    t = load_template("demo", RAIZ / "templates")
    raro = "{" + chr(92) + "an7}Hola" + chr(92) + "N" + "{" + chr(92) + "b1}mundo\nfin"
    ass = subs.generar_ass([(raro, 0, 1)], t.subtitulos, t.formato.ancho, t.formato.alto)
    linea = [x for x in ass.splitlines() if x.startswith("Dialogue:")][0]
    texto = linea.split(",,0,0,0,,", 1)[1]
    assert "{" not in texto and "}" not in texto and chr(92) not in texto
    assert "Hola" in texto and "mundo" in texto and "fin" in texto
    assert len([x for x in ass.splitlines() if x.startswith("Dialogue:")]) == 1  # el salto de linea no crea otro evento
