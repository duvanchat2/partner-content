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


# ---------- 0.3.42 · revision que si avisa (casos del informe de pruebas del editor) ----------
def _png(ruta: Path, ancho: int, alto: int) -> Path:
    """PNG minimo (solo la cabecera importa para medirlo)."""
    import struct
    import zlib
    def trozo(tipo, datos):
        return struct.pack(">I", len(datos)) + tipo + datos + struct.pack(">I", zlib.crc32(tipo + datos) & 0xFFFFFFFF)
    fila = b"\x00" + b"\x00\x00\x00\x00" * ancho
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_bytes(b"\x89PNG\r\n\x1a\n" + trozo(b"IHDR", struct.pack(">IIBBBBB", ancho, alto, 8, 6, 0, 0, 0))
                     + trozo(b"IDAT", zlib.compress(fila * alto)) + trozo(b"IEND", b""))
    return ruta


def _receta_logo(tmp_path, **grafico):
    logo = _png(tmp_path / "MARCA" / "graficos" / "logo.png", 200, 80)
    g = {"archivo": str(logo), "desde": 0, "hasta": 3, "x": 0.5, "y": 0.4, "ancho": 0.2, **grafico}
    p = tmp_path / "trabajo" / "R.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"C1": {"nombre": "01 PRUEBA", "keep": [[1.0, 20.0]], "graficos": [g]}}), encoding="utf-8")
    return p


GRAFICOS_ON = {"activo": True, "ancho_max": 0.3, "max_por_clip": 3}
ROTULO = {"activo": True, "tamano": 58, "tamano_sub": 40, "color_texto": "#FFFFFF", "color_sub": "#FFFFFF",
          "posicion": "arriba", "margen_v": 320}


def test_logo_arriba_a_la_derecha_es_error(tmp_path):
    """Informe, paso 12: logo arriba a la derecha (x 0.82, y 0.1) en la barra de Instagram."""
    p = _estilo(tmp_path, graficos=GRAFICOS_ON)
    r = validar_estilo.validar(p, TPL_DIR, "demo", _receta_logo(tmp_path, x=0.82, y=0.1))
    assert not r["valida"]
    assert any("barra de arriba de Instagram" in e and "logo.png" in e for e in r["errores"]), r


def test_logo_en_la_columna_de_botones_y_abajo_es_error(tmp_path):
    p = _estilo(tmp_path, graficos=GRAFICOS_ON)
    r = validar_estilo.validar(p, TPL_DIR, "demo", _receta_logo(tmp_path, x=0.92, y=0.6))
    assert any("botones de la derecha" in e for e in r["errores"]), r
    r = validar_estilo.validar(p, TPL_DIR, "demo", _receta_logo(tmp_path, x=0.5, y=0.85))
    assert any("descripcion y los botones de abajo" in e for e in r["errores"]), r


def test_logo_en_zona_libre_pasa(tmp_path):
    p = _estilo(tmp_path, graficos=GRAFICOS_ON)
    r = validar_estilo.validar(p, TPL_DIR, "demo", _receta_logo(tmp_path, x=0.5, y=0.25))
    assert r["valida"], r


def test_logo_no_se_revisa_si_el_estilo_no_dibuja_graficos(tmp_path):
    """Regla de oro: con graficos apagados el render no los dibuja, asi que no hay nada que corregir."""
    r = validar_estilo.validar(_estilo(tmp_path), TPL_DIR, "demo", _receta_logo(tmp_path, x=0.82, y=0.1))
    assert r["valida"], r


def test_azul_sobre_fondo_oscuro_es_error(tmp_path):
    """Informe, paso 10: «Cabello» en azul (#3D6BFF) con borde negro se lee poco sobre el fondo oscuro."""
    p = _estilo(tmp_path, rotulos={**ROTULO, "color_sub": "#3D6BFF"})
    r = validar_estilo.validar(p, TPL_DIR, "demo")
    assert not r["valida"]
    assert any("segunda linea de los rotulos (#3D6BFF)" in e and "fondo oscuro" in e for e in r["errores"]), r


def test_rotulo_blanco_y_acento_amarillo_pasan(tmp_path):
    p = _estilo(tmp_path, rotulos=ROTULO, gancho__activo=True)
    r = validar_estilo.validar(p, TPL_DIR, "demo")
    assert r["valida"], r


def test_rotulo_pegado_a_la_barra_avisa(tmp_path):
    """Informe, paso 10: rotulo a 260 px del borde (pasa el minimo, pero queda pegado a la barra)."""
    r = validar_estilo.validar(_estilo(tmp_path, rotulos={**ROTULO, "margen_v": 260}), TPL_DIR, "demo")
    assert r["valida"] and any("pegados a la barra" in a for a in r["avisos"]), r


def test_texto_en_la_interfaz_y_letra_chica_son_error(tmp_path):
    p = _estilo(tmp_path, subtitulos__margen_vertical=200, gancho={
        "activo": True, "palabras_max": 4, "duracion_s": 3, "color_acento": "#FFD400", "tamano": 40, "posicion": "abajo"})
    r = validar_estilo.validar(p, TPL_DIR, "demo")
    txt = " ".join(r["errores"])
    assert "la descripcion de Instagram los tapa" in txt
    assert "Gancho de 40 px" in txt
    assert "Gancho abajo" in txt


def test_receta_que_baja_los_subtitulos_es_error(tmp_path):
    p = _estilo(tmp_path)
    rec = {"keep": [[1.0, 9.0]], "margen_v": 150}
    r = validar_estilo.validar(p, TPL_DIR, "demo", rec)
    assert any("baja los subtitulos" in e for e in r["errores"]), r


def test_comando_validar_estilo_con_receta(tmp_path, capsys):
    p = _estilo(tmp_path, graficos=GRAFICOS_ON)
    rec = _receta_logo(tmp_path, x=0.82, y=0.1)
    assert cli.main(["validar-estilo", "--plantilla-archivo", str(p), "--receta", str(rec)]) == 1
    salida = capsys.readouterr().out
    assert any("barra de arriba" in e for e in json.JSONDecoder().raw_decode(salida)[0]["errores"])


# ---------- 0.3.42 · reporte honesto de la muestra ----------
from app.templates import describir  # noqa: E402


def test_describe_solo_lo_que_la_muestra_tiene(tmp_path):
    """Informe, paso 8: se dijo «subtitulos de una palabra con gancho amarillo arriba» y la muestra no tenia gancho."""
    p = _estilo(tmp_path, subtitulos__tamano=86)                 # base: gancho apagado, sin palabras_por_bloque
    d = describir.describir(p)
    assert "gancho" in d["no_tiene"] and "Gancho" not in d["texto"]
    assert "una palabra" not in d["texto"].replace("no se resalta una palabra", "")
    assert "bloques de hasta 22 letras" in d["texto"] and "blanco" in d["texto"] and "abajo" in d["texto"]
    assert {"zoom", "pantalla partida"} <= set(d["no_tiene"])


def test_describe_palabras_gancho_y_rotulos_con_receta(tmp_path):
    p = _estilo(tmp_path, subtitulos__palabras_por_bloque=1, subtitulos__mayusculas=True, gancho__activo=True, rotulos=ROTULO)
    rec = {"keep": [[1.0, 9.0]], "rotulos": [{"desde": 0, "hasta": 3, "texto": "7:22 am", "sub": "Cabello"}]}
    d = describir.describir(p, rec)
    assert "de 1 palabra por pantalla" in d["texto"] and "MAYUSCULAS" in d["texto"]
    assert "Gancho de 4 palabras" in d["texto"] and "amarillo" in d["texto"]
    assert "1 rotulo " in d["texto"]
    # la plantilla tiene rotulos, pero esta receta no pide ninguno: no se dice que los tiene
    assert "rotulos" in " ".join(describir.describir(p)["no_tiene"]) and "rotulo" not in describir.describir(p)["texto"]


def test_nombres_de_color():
    assert [describir.nombre_color(c) for c in ("#FFFFFF", "#000000", "#3D6BFF", "#FFD400", "#F2C6D0")] == \
        ["blanco", "negro", "azul", "amarillo", "rosado"]


def test_comando_describir_estilo(tmp_path, capsys):
    assert cli.main(["describir-estilo", "--plantilla-archivo", str(_estilo(tmp_path))]) == 0
    assert "Subtitulos" in json.JSONDecoder().raw_decode(capsys.readouterr().out)[0]["texto"]


def test_subtitulos_al_centro_avisan_que_el_margen_no_se_usa(tmp_path):
    """Con alineacion 5 el margen_vertical no mueve el texto (queda en el centro): se avisa, no se acepta en silencio."""
    p = _estilo(tmp_path, subtitulos__alineacion=5, subtitulos__margen_vertical=40)
    r = validar_estilo.validar(p, TPL_DIR, "demo")
    assert any("Subtitulos al centro" in a and "no se usa" in a for a in r["avisos"]), r["avisos"]


def test_subtitulos_abajo_con_margen_chico_siguen_siendo_error_y_sin_aviso_de_centro(tmp_path):
    p = _estilo(tmp_path, subtitulos__alineacion=2, subtitulos__margen_vertical=40)
    r = validar_estilo.validar(p, TPL_DIR, "demo")
    assert any("Subtitulos abajo con margen 40" in e for e in r["errores"]), r["errores"]
    assert not any("al centro" in a for a in r["avisos"])
