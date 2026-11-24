"""Transcripcion como texto pegable: formato exacto, ida y vuelta sin perdida hacia keep y piezas."""
import random

import pytest

from app.render.receta import Receta
from app.transcribe import texto
from app.transcribe.texto import Linea, a_tramos, formatear, parsear

PALABRAS = [
    {"word": "Hola", "start": 12.43, "end": 12.8},
    {"word": "a", "start": 12.8, "end": 12.9},
    {"word": "todos.", "start": 12.9, "end": 13.52},
    {"word": "Hoy", "start": 15.0, "end": 15.3},
    {"word": "vamos", "start": 15.3, "end": 15.7},
    {"word": "a", "start": 15.7, "end": 15.8},
    {"word": "hablar", "start": 15.8, "end": 16.31},
]


def test_formato_una_linea_por_frase_con_inicio_y_fin():
    assert formatear(PALABRAS) == (
        "[00:12.4-00:13.6] Hola a todos.\n"
        "[00:15.0-00:16.4] Hoy vamos a hablar"
    )


def test_con_centesimas_las_marcas_son_exactas():
    assert formatear(PALABRAS, decimales=2).splitlines()[0] == "[00:12.43-00:13.52] Hola a todos."


def test_redondeo_hacia_fuera_nunca_recorta_y_no_cae_en_la_trampa_del_flotante():
    # 12.3 en binario es 12.2999...: un floor directo daria 12.2
    assert formatear([{"word": "x", "start": 12.3, "end": 12.4}]) == "[00:12.3-00:12.4] x"
    # inicio hacia abajo, fin hacia arriba
    assert formatear([{"word": "x", "start": 12.31, "end": 12.41}]) == "[00:12.3-00:12.5] x"


def test_los_minutos_pueden_pasar_de_59():
    t = formatear([{"word": "fin.", "start": 3725.12, "end": 3726.0}])
    assert t == "[62:05.1-62:06.0] fin."
    assert parsear(t)[0].ini == 3725.1


@pytest.mark.parametrize("decimales", [1, 2])
def test_ida_y_vuelta_sin_perdida_con_palabras_al_azar(decimales):
    rng = random.Random(7)
    t, words = 0.0, []
    for _ in range(300):
        t += rng.choice([0.0, 0.01, 0.2, 0.7, 2.5])
        d = round(rng.uniform(0.05, 0.9), 2)
        words.append({"word": rng.choice(["casa", "la", "idea.", "claro,", "¿si?", "bien"]),
                      "start": round(t, 2), "end": round(t + d, 2)})
        t += d
    out = formatear(words, decimales)
    lineas = parsear(out)
    i = 0
    for ln in lineas:
        n = len(ln.texto.split())
        grupo = words[i:i + n]
        i += n
        # cada linea contiene a todas sus palabras: ninguna silaba queda fuera del intervalo
        assert ln.ini <= grupo[0]["start"] + 1e-9 and ln.fin >= grupo[-1]["end"] - 1e-9, (ln, grupo[0], grupo[-1])
        if decimales == 2:  # con centesimas coincide exacto con las palabras
            assert ln.ini == grupo[0]["start"] and ln.fin == grupo[-1]["end"]
        else:
            assert ln.ini > grupo[0]["start"] - 0.1 and ln.fin < grupo[-1]["end"] + 0.1
    assert i == len(words)  # no se perdio ni se repitio ninguna palabra


def test_de_las_lineas_elegidas_salen_keep_y_piezas_validos():
    lineas = parsear(formatear(PALABRAS))
    # pausa de 1,4 s entre las dos frases (> 1,0 s): dos tramos, como [[a,b],[c,d]] de la receta de Dylan
    tramos = a_tramos(lineas)
    assert tramos == [(12.4, 13.6), (15.0, 16.4)]
    r = Receta(keep=tramos, piezas=tramos)
    assert r.tramos == tramos
    # con una tolerancia mayor se unen en un tramo continuo
    assert a_tramos(lineas, union_max_s=2.0) == [(12.4, 16.4)]
    assert a_tramos(lineas[:1]) == [(12.4, 13.6)]  # una sola frase


def test_lineas_fuera_de_orden_y_solapadas_se_ordenan_y_unen():
    ls = [Linea(10.0, 12.0, "b"), Linea(1.0, 3.0, "a"), Linea(11.5, 14.0, "c")]
    assert a_tramos(ls) == [(1.0, 3.0), (10.0, 14.0)]


def test_parsear_acepta_lo_que_imprime_y_rechaza_lo_que_no_tiene_formato():
    assert parsear("\n[00:01.5-00:02.0] hola\n\n") == [Linea(1.5, 2.0, "hola")]
    assert parsear("[00:01.50 - 00:02.00]   hola   ")[0] == Linea(1.5, 2.0, "hola")
    with pytest.raises(ValueError, match="linea 2"):
        parsear("[00:01.5-00:02.0] ok\nsin marca")
    with pytest.raises(ValueError, match="final debe ser mayor"):
        parsear("[00:05.0-00:04.0] al reves")


def test_una_pausa_larga_o_el_tope_de_palabras_abren_linea_nueva():
    sin_punto = [{"word": f"p{i}", "start": i * 0.3, "end": i * 0.3 + 0.2} for i in range(30)]
    assert len(formatear(sin_punto).splitlines()) == 3  # 14 + 14 + 2
    con_pausa = [{"word": "a", "start": 0.0, "end": 0.3}, {"word": "b", "start": 1.0, "end": 1.3}]
    assert len(formatear(con_pausa).splitlines()) == 2
    assert texto.MAX_PALABRAS_LINEA == 14


def test_sin_palabras_el_texto_esta_vacio_y_decimales_invalidos_fallan():
    assert formatear([]) == ""
    with pytest.raises(ValueError):
        formatear(PALABRAS, decimales=3)
