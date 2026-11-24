"""Valida el JSON que sale de la ficha Clips, sin levantar el servidor.

Uso:
    python scripts/validar_recetas.py recetas.json [--plantilla kenny]

Sale con codigo 0 si todas las recetas son validas y 1 si alguna falla.
"""
import argparse
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from app.render.validar import resumen, validar_recetas  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Valida recetas de clips (formato clips.json).")
    p.add_argument("archivo", type=Path, help="JSON con una receta o varias por clave")
    p.add_argument("--plantilla", help="plantilla de templates/ para revisar regla, musica y pausas")
    p.add_argument("--templates-dir", type=Path, default=RAIZ / "templates")
    a = p.parse_args(argv)

    try:
        datos = json.loads(a.archivo.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        print(f"No se pudo leer {a.archivo}: {e}")
        return 1

    chequeo = None
    if a.plantilla:
        import dataclasses
        from app.config import get_settings
        from app.render.service import Renderer
        s = dataclasses.replace(get_settings(), templates_dir=a.templates_dir)
        renderer = Renderer(s, lambda video: {})
        chequeo = lambda r: renderer.validar(r, a.plantilla)  # noqa: E731

    try:
        out = resumen(validar_recetas(datos, chequeo))
    except ValueError as e:
        print(f"JSON invalido: {e}")
        return 1
    for c in out["clips"]:
        marca = "OK " if c["valida"] else "MAL"
        dur = f"{c['duracion_s']:g} s" if c["duracion_s"] is not None else "-"
        print(f"[{marca}] {c['clave']} ({dur})")
        for e in c["errores"]:
            print(f"      error: {e}")
        for w in c["advertencias"]:
            print(f"      aviso: {w}")
    print("Todas validas." if out["valida"] else "Hay recetas con errores.")
    return 0 if out["valida"] else 1


if __name__ == "__main__":
    sys.exit(main())
