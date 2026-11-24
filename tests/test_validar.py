"""Validador de recetas de la ficha Clips: funcion, POST /recetas/validar y script."""
import json
import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.render.validar import separar_recetas, validar_recetas
from scripts.validar_recetas import main as script

RAIZ = Path(__file__).resolve().parent.parent
BUENA = {"nombre": "01 PRUEBA", "cx": 0.5, "reglas": "respiro", "keep": [[1.0, 12.0], [14.0, 30.0]]}
client = TestClient(app)


def _por_clave(res):
    return {r.clave: r for r in res}


def test_una_receta_sola_y_varias_por_clave():
    assert list(separar_recetas(BUENA)) == ["clip"]
    assert list(separar_recetas({"C1": BUENA, "C2": BUENA})) == ["C1", "C2"]
    with pytest.raises(ValueError):
        separar_recetas([])


def test_receta_buena_pasa_con_su_duracion():
    (r,) = validar_recetas(BUENA)
    assert r.valida and r.errores == [] and r.duracion_s == 27.0 and r.advertencias == []


def test_formato_de_dylan_con_pausa_y_musica_es_valido():
    dylan = {"C1138": {"nombre": "40 LA SUERTE", "cx": 0.5, "reglas": "respiro",
                       "keep": [[1.05, 8.42], [11.2, 29.9]], "piezas": [[1.05, 8.42], [11.2, 29.9]],
                       "pausa": [[29.9, 0.6]], "musica": "Gravitational Forces.mp3", "mus_off": 44, "mus_lufs": -31}}
    (r,) = validar_recetas(dylan)
    assert r.valida, r.errores


def test_errores_claros_campo_desconocido_y_tramo_al_reves():
    res = _por_clave(validar_recetas({"A": {**BUENA, "guion": "x"}, "B": {"keep": [[5, 2]]}, "C": {"nombre": "sin tramos"}}))
    assert not res["A"].valida and "guion: campo no soportado por el taller" in res["A"].errores
    assert not res["B"].valida and any("tramo invalido" in e for e in res["B"].errores)
    assert not res["C"].valida and any("keep" in e for e in res["C"].errores)


def test_advierte_duracion_fuera_de_15_a_90_y_momentos_reusados():
    res = _por_clave(validar_recetas({"corto": {"keep": [[0, 5]]}, "X": {"keep": [[10, 40]]}, "Y": {"keep": [[35, 60]]}}))
    assert res["corto"].valida and any("15 a 90" in w for w in res["corto"].advertencias)
    assert "reusa momentos del clip Y" in res["X"].advertencias
    assert "reusa momentos del clip X" in res["Y"].advertencias


def test_endpoint_sin_plantilla(settings):
    r = client.post("/recetas/validar", json={"recetas": {"C1": BUENA, "C2": {"keep": [[3, 1]]}}})
    assert r.status_code == 200
    body = r.json()
    assert body["valida"] is False
    assert [c["valida"] for c in body["clips"]] == [True, False]


def _plantillas(destino: Path) -> Path:
    """Copia templates/ y crea la carpeta de musica, que no va en el repo (la manda Dylan)."""
    shutil.copytree(RAIZ / "templates", destino)
    (destino / "musica").mkdir(exist_ok=True)
    return destino


def test_endpoint_revisa_la_plantilla(settings):
    _plantillas(settings.templates_dir)
    ok = client.post("/recetas/validar", json={"recetas": BUENA, "plantilla": "kenny"}).json()
    assert ok["valida"] is True, ok
    mal = client.post("/recetas/validar", json={"recetas": {**BUENA, "reglas": "no-existe"}, "plantilla": "kenny"}).json()
    assert mal["valida"] is False and "no-existe" in mal["clips"][0]["errores"][0]


def test_endpoint_json_vacio_es_422(settings):
    assert client.post("/recetas/validar", json={"recetas": {}}).status_code == 422


def test_script_codigo_de_salida(tmp_path, capsys):
    bien = tmp_path / "bien.json"
    bien.write_text(json.dumps({"C1": BUENA}), encoding="utf-8")
    mal = tmp_path / "mal.json"
    mal.write_text(json.dumps({"C1": {"keep": [[9, 1]]}}), encoding="utf-8")
    assert script([str(bien)]) == 0
    assert script([str(mal)]) == 1
    tpl = _plantillas(tmp_path / "templates")
    assert script([str(bien), "--plantilla", "kenny", "--templates-dir", str(tpl)]) == 0
    assert "Todas validas." in capsys.readouterr().out


def test_duracion_usa_piezas_si_vienen():
    (r,) = validar_recetas({"keep": [[0, 60]], "piezas": [[0, 10], [20, 30]]})
    assert r.duracion_s == 20.0
