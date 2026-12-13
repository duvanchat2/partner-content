"""0.3.41 · Validador del estilo de un cliente (Editor por capas)."""
import json
import shutil
from pathlib import Path

import yaml

from app import cli
from app.templates import validar_estilo

RAIZ = Path(__file__).resolve().parent.parent
TPL_DIR = RAIZ / "templates"


def _estilo(tmp_path, **cambios):
    d = yaml.safe_load((TPL_DIR / "demo.yaml").read_text(encoding="utf-8"))
    for ruta, v in cambios.items():
        cur = d
        partes = ruta.split("__")
        for k in partes[:-1]:
            cur = cur.setdefault(k, {})
        cur[partes[-1]] = v
    p = tmp_path / "estilo" / "plantilla.yaml"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    return p


def test_la_base_tal_cual_es_valida_y_sin_cambios(tmp_path):
    r = validar_estilo.validar(_estilo(tmp_path), TPL_DIR, "demo")
    assert r["valida"], r
    assert r["cambios"] == []


def test_detecta_letra_chica_rotulos_tapados_y_audio_fuera(tmp_path):
    d = yaml.safe_load((TPL_DIR / "demo.yaml").read_text(encoding="utf-8"))
    alto = d["formato"]["alto"]
    p = _estilo(tmp_path, subtitulos__tamano=10, audio__objetivo_lufs=-8,
                rotulos={"activo": True, "tamano": 60, "tamano_sub": 40, "color_texto": "#FFFFFF", "color_sub": "#F2C6D0",
                         "posicion": "arriba", "margen_v": 10})
    r = validar_estilo.validar(p, TPL_DIR, "demo")
    assert not r["valida"]
    txt = " ".join(r["errores"])
    assert "muy pequenos" in txt and "LUFS" in txt
    if alto > d["formato"]["ancho"]:
        assert "barra de Instagram" in txt
    assert any(c.startswith("subtitulos.tamano") for c in r["cambios"])


def test_un_estilo_dentro_de_templates_no_se_acepta(tmp_path):
    dst = tmp_path / "templates"
    shutil.copytree(TPL_DIR, dst)
    r = validar_estilo.validar(dst / "demo.yaml", dst, "demo")
    assert any("nunca dentro de templates" in e for e in r["errores"])


def test_un_bloque_que_no_existe_no_pasa_el_esquema(tmp_path):
    r = validar_estilo.validar(_estilo(tmp_path, marco_rec={"activo": True}), TPL_DIR, "demo")
    assert not r["valida"] and "esquema" in r["errores"][0]


def test_contraste():
    assert validar_estilo.contraste("#FFFFFF", "#000000") == 21.0
    assert validar_estilo.contraste("#FFFFFF", "#FFFFFE") < 1.1


def test_comando_validar_estilo(tmp_path, capsys):
    assert cli.main(["validar-estilo", "--plantilla-archivo", str(_estilo(tmp_path))]) == 0
    salida = capsys.readouterr().out
    assert json.JSONDecoder().raw_decode(salida)[0]["valida"] is True
