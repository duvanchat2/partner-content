"""0.3.35 · editar --plantilla-archivo: la plantilla del cliente vive fuera del repo (<carpeta>/estilo/plantilla.yaml)."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

from app import cli
from app.templates.loader import TemplateError, TemplateNotFound, cargar, load_template_file

RAIZ = Path(__file__).resolve().parent.parent
ffmpeg = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="requiere FFmpeg")


def _plantilla_cliente(carpeta: Path, **cambios) -> Path:
    """Copia de demo con otro nombre y otro formato, guardada fuera de templates/ (como la del cliente)."""
    d = yaml.safe_load((RAIZ / "templates" / "demo.yaml").read_text(encoding="utf-8"))
    d["nombre"] = "estilo-cliente"
    d["formato"].update(ancho=1080, alto=1350)
    for k, v in cambios.items():
        d[k] = v
    p = carpeta / "estilo" / "plantilla.yaml"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    return p


def test_carga_una_plantilla_por_ruta_sin_exigir_que_el_nombre_coincida(tmp_path):
    p = _plantilla_cliente(tmp_path)
    tpl = load_template_file(p)
    assert tpl.nombre == "estilo-cliente" and (tpl.formato.ancho, tpl.formato.alto) == (1080, 1350)
    assert cargar(p, RAIZ / "templates").nombre == "estilo-cliente"
    assert cargar("demo", RAIZ / "templates").nombre == "demo"  # por nombre, igual que siempre


def test_errores_claros_si_no_existe_o_no_valida(tmp_path):
    with pytest.raises(TemplateNotFound, match="No encontre el archivo de plantilla"):
        load_template_file(tmp_path / "no.yaml")
    malo = _plantilla_cliente(tmp_path, inventado=1)
    with pytest.raises(TemplateError, match="no es valida: inventado"):
        load_template_file(malo)
    roto = tmp_path / "roto.yaml"
    roto.write_text("nombre: [sin cerrar", encoding="utf-8")
    with pytest.raises(TemplateError, match="YAML invalido"):
        load_template_file(roto)


def test_cli_plantilla_archivo_inexistente_o_invalida_sale_con_1(tmp_path, capsys):
    r = tmp_path / "r.json"
    r.write_text(json.dumps({"piezas": [[0, 1]]}), encoding="utf-8")
    base = ["editar", "--video", str(tmp_path / "v.mp4"), "--receta", str(r), "--salida", str(tmp_path / "c.mp4")]
    assert cli.main(base + ["--plantilla-archivo", str(tmp_path / "no.yaml")]) == 1
    assert "No encontre el archivo de plantilla" in capsys.readouterr().err
    malo = _plantilla_cliente(tmp_path, inventado=1)
    assert cli.main(base + ["--plantilla-archivo", str(malo)]) == 1
    assert "no es valida" in capsys.readouterr().err


def test_cli_plantilla_y_plantilla_archivo_son_excluyentes(tmp_path):
    base = ["editar", "--video", "v.mp4", "--receta", "r.json", "--salida", "c.mp4"]
    with pytest.raises(SystemExit) as e:
        cli.main(base + ["--plantilla", "demo", "--plantilla-archivo", "p.yaml"])
    assert e.value.code == 2
    with pytest.raises(SystemExit):
        cli.main(base)  # una de las dos es obligatoria


@ffmpeg
def test_editar_con_plantilla_archivo_usa_su_formato_y_las_fuentes_de_templates(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("TEMPLATES_DIR", raising=False)  # fuentes/ se resuelve contra templates/ del motor
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    v = tmp_path / "v.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=1280x720:rate=30:d=3",
                    "-f", "lavfi", "-i", "sine=f=220:d=3", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", str(v)], check=True)
    r = tmp_path / "r.json"
    r.write_text(json.dumps({"piezas": [[0.2, 2.2]]}), encoding="utf-8")
    t = tmp_path / "t.json"
    t.write_text(json.dumps({"words": [{"word": "Hola", "start": 0.5, "end": 0.9}]}), encoding="utf-8")
    out = tmp_path / "c.mp4"
    code = cli.main(["editar", "--video", str(v), "--receta", str(r), "--plantilla-archivo",
                     str(_plantilla_cliente(tmp_path / "cliente")), "--salida", str(out), "--transcripcion", str(t)])
    assert code == 0, capsys.readouterr()
    sonda = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                       "stream=width,height", "-of", "json", str(out)],
                                      capture_output=True, text=True).stdout)["streams"][0]
    assert (sonda["width"], sonda["height"]) == (1080, 1350)
