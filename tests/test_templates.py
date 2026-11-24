import shutil
from pathlib import Path

import pytest
import yaml
from fastapi.testclient import TestClient

from app.main import app
from app.templates.loader import TemplateError, TemplateNotFound, list_templates, load_template, missing_assets

REAL = Path(__file__).parent.parent / "templates" / "kenny.yaml"


@pytest.fixture
def tdir(tmp_path):
    d = tmp_path / "templates"
    d.mkdir()
    shutil.copy(REAL, d / "kenny.yaml")
    return d


def _editar(tdir, fn):
    p = tdir / "kenny.yaml"
    data = yaml.safe_load(p.read_text(encoding="utf-8"))
    fn(data)
    p.write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")


def test_kenny_yaml_real_es_valida():
    tpl = load_template("kenny", REAL.parent)
    assert (tpl.formato.ancho, tpl.formato.alto) == (1440, 1080)
    assert tpl.audio.musica.lufs_defecto == -31
    assert tpl.cortes.reglas["respiro"].pausa_minima_s == 1.5


def test_demo_yaml_real_es_valida_vertical_sin_lut_ni_musica():
    tpl = load_template("demo", REAL.parent)
    assert (tpl.formato.ancho, tpl.formato.alto) == (1080, 1920)          # 9:16
    assert tpl.color.lut == []                                            # sin LUT
    assert tpl.subtitulos.fuente == "TeXGyreHeros" and tpl.subtitulos.activo  # nombre de familia del .otf
    assert tpl.cortes.regla_defecto == "respiro" and tpl.audio.objetivo_lufs == -15
    # la fuente va con la plantilla (en Windows no viene instalada) y no le falta ningun archivo
    assert (REAL.parent / tpl.subtitulos.carpeta_fuentes / "texgyreheros-regular.otf").is_file()
    assert missing_assets(tpl, REAL.parent) == []


def test_al_cambiar_el_yaml_cambia_el_resultado_sin_tocar_codigo(tdir):
    assert load_template("kenny", tdir).salida.crf == 17
    _editar(tdir, lambda d: d["salida"].__setitem__("crf", 23))
    assert load_template("kenny", tdir).salida.crf == 23


def test_campo_faltante_es_error_no_valor_por_defecto(tdir):
    _editar(tdir, lambda d: d["subtitulos"].pop("tamano"))
    with pytest.raises(TemplateError, match="tamano"):
        load_template("kenny", tdir)


def test_campo_desconocido_se_rechaza(tdir):
    _editar(tdir, lambda d: d.__setitem__("zoom", 1.2))
    with pytest.raises(TemplateError, match="zoom"):
        load_template("kenny", tdir)


def test_color_y_regla_invalidos(tdir):
    _editar(tdir, lambda d: d["subtitulos"].__setitem__("color_texto", "blanco"))
    with pytest.raises(TemplateError, match="color"):
        load_template("kenny", tdir)
    shutil.copy(REAL, tdir / "kenny.yaml")
    _editar(tdir, lambda d: d["cortes"].__setitem__("regla_defecto", "inventada"))
    with pytest.raises(TemplateError, match="regla_defecto"):
        load_template("kenny", tdir)


def test_rutas_absolutas_o_con_punto_punto_se_rechazan(tdir):
    _editar(tdir, lambda d: d["color"].__setitem__("lut", ["../../etc/x.cube"]))
    with pytest.raises(TemplateError, match="ruta no permitida"):
        load_template("kenny", tdir)


def test_nombre_invalido_o_inexistente(tdir):
    with pytest.raises(TemplateError):
        load_template("../kenny", tdir)
    with pytest.raises(TemplateNotFound):
        load_template("otro", tdir)


def test_nombre_debe_coincidir_con_el_archivo(tdir):
    _editar(tdir, lambda d: d.__setitem__("nombre", "otro"))
    with pytest.raises(TemplateError, match="no coincide"):
        load_template("kenny", tdir)


def test_lista_y_assets_faltantes(tdir):
    assert list_templates(tdir) == ["kenny"]
    tpl = load_template("kenny", tdir)
    assert set(missing_assets(tpl, tdir)) == {"lut/kenny_a.cube", "lut/kenny_b.cube", "musica"}
    (tdir / "lut").mkdir()
    (tdir / "lut" / "kenny_a.cube").write_text("x")
    (tdir / "lut" / "kenny_b.cube").write_text("x")
    (tdir / "musica").mkdir()
    assert missing_assets(tpl, tdir) == []


def test_endpoints(settings, tdir):
    from dataclasses import replace

    from app.config import get_settings

    s = replace(settings, templates_dir=tdir)
    app.dependency_overrides[get_settings] = lambda: s
    c = TestClient(app)
    assert c.get("/templates").json() == {"templates": ["kenny"]}
    r = c.get("/templates/kenny").json()
    assert r["template"]["formato"]["ancho"] == 1440
    assert "musica" in r["assets_faltantes"]
    assert c.get("/templates/otro").status_code == 404
    assert c.get("/templates/Kenny").status_code == 422
