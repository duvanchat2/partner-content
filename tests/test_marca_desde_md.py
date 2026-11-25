"""marca.json desde el MD: colores, fuente, cuenta y lo que falta."""
import json
from pathlib import Path

from scripts.marca_desde_md import luminancia, main, marca_desde_md

RAIZ = Path(__file__).resolve().parent.parent


def test_md_de_ejemplo_completo():
    m = marca_desde_md((RAIZ / "demo/cliente-demo/MD.md").read_text(encoding="utf-8"), cid="demo")
    assert m["id"] == "demo" and m["nombre"].startswith("Dra. Laura")
    assert m["handle"] == "@dralaura.demo"
    t = m["tema"]
    assert (t["acc"], t["ink"], t["fg"]) == ("#2bb6a3", "#0b0f14", "#eef2f6")
    assert t["head"] == t["body"] == "Inter" and t["fonts"].startswith("Inter:")
    assert "Dra. Laura" in m["logo"] and m["faltan"] == []


def test_plantilla_vacia_usa_valores_por_defecto_y_dice_que_falta():
    m = marca_desde_md((RAIZ / "docs/creator-os/plantillas/MD-cliente/MD_PLANTILLA.md").read_text(encoding="utf-8"))
    assert m["tema"]["acc"] == "#3d6bff" and m["handle"] == ""
    assert any("colores" in f for f in m["faltan"]) and any("tipograf" in f for f in m["faltan"])


def test_fondo_claro_no_se_usa_como_fondo():
    md = "# MD de marca: Café Sol\n- **Colores de marca:** fondo crema #f5efe6, acento naranja #e8590c\n"
    m = marca_desde_md(md)
    assert luminancia(m["tema"]["ink"]) < 0.1 and m["tema"]["acc"] == "#e8590c"
    assert any("fondo de marca" in f for f in m["faltan"]) and m["id"] == "cafe-sol"


def test_script_escribe_el_archivo(tmp_path):
    out = tmp_path / "marca.json"
    assert main([str(RAIZ / "demo/cliente-demo/MD.md"), "--salida", str(out), "--id", "demo"]) == 0
    assert json.loads(out.read_text(encoding="utf-8"))["tema"]["acc"] == "#2bb6a3"
