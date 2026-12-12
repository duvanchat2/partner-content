"""0.3.40 · Pistas para el editor de la plataforma y cambios de musica y duracion."""
from pathlib import Path

import pytest

from app.render import cambios
from app.render.receta import Receta
from app.render.service import _pistas
from app.templates.loader import load_template

RAIZ = Path(__file__).resolve().parent.parent
TPL = load_template("kenny", RAIZ / "templates")


def test_pistas_en_tiempos_del_clip(tmp_path):
    (tmp_path / "lofi.mp3").write_bytes(b"x")
    (tmp_path / "notas.txt").write_bytes(b"x")
    pieces = [(10.0, 15.0), (20.0, 26.0)]
    items = [("Hola a todos", 0.0, 1.5), ("esto es", 5.2, 6.0)]
    p = _pistas(pieces, {0: 0.3}, 11.3, items, Receta(piezas=pieces, musica="lofi.mp3"), tmp_path, None)
    assert p["tramos"] == [[0.0, 5.0], [5.3, 11.3]]
    assert p["subtitulos"][1] == [5.2, 6.0, "esto es"]
    assert p["musica"] == "lofi.mp3" and p["musica_disponibles"] == ["lofi.mp3"]
    assert p["duracion_s"] == 11.3
    assert any("1 pausas" in e[1] for e in p["etapas"])


def test_pistas_sin_carpeta_de_musica(tmp_path):
    p = _pistas([(0.0, 4.0)], {}, 4.0, [], Receta(piezas=[(0.0, 4.0)]), tmp_path / "no", ("g",))
    assert p["musica_disponibles"] == [] and p["musica"] is None
    assert p["etapas"][0][0] == "bolt"


def test_lee_musica_y_duracion():
    L = cambios.leer([{"tipo": "musica", "archivo": "lofi.mp3"}, {"tipo": "musica", "archivo": ""}, {"tipo": "duracion", "segundos": 30}])
    assert [c.tipo for c in L] == ["musica", "musica", "duracion"]
    assert L[1].archivo is None


@pytest.mark.parametrize("dato, msg", [
    ([{"tipo": "musica", "archivo": "../x.mp3"}], "solo el nombre"),
    ([{"tipo": "duracion", "segundos": 0}], "greater than 0"),
])
def test_musica_y_duracion_mal_escritas(dato, msg):
    with pytest.raises(cambios.CambioError, match=msg):
        cambios.leer(dato)


def test_aplicar_cambia_o_quita_la_musica_y_deja_la_duracion_al_editor():
    pieces = [(0.0, 10.0)]
    r = Receta(piezas=pieces, musica="vieja.mp3")
    nueva, pz, _ = cambios.aplicar(cambios.leer([{"tipo": "musica", "archivo": "lofi.mp3"}]), r, pieces, {}, [], TPL.subtitulos)
    assert nueva.musica == "lofi.mp3" and pz == pieces
    sin, _, _ = cambios.aplicar(cambios.leer([{"tipo": "musica"}, {"tipo": "duracion", "segundos": 5}]), r, pieces, {}, [], TPL.subtitulos)
    assert sin.musica is None
