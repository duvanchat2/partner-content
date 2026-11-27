#!/usr/bin/env bash
# Arma la carpeta del repo de descarga para clientes (sin docs internos ni datos de otros clientes).
# Uso: scripts/paquete-cliente.sh <carpeta-destino-vacia>
set -euo pipefail
dst="${1:?carpeta destino}"; src="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$dst/docs/creator-os"
for p in app instalador plugin plataforma requirements.txt INSTALAR.md .claude-plugin; do cp -R "$src/$p" "$dst/"; done
cp -R "$src/docs/creator-os/plantillas" "$dst/docs/creator-os/"
cp "$src/docs/creator-os/CONTRATO-DATOS.md" "$dst/docs/creator-os/"
printf '__pycache__/\n.venv/\ncreator-os.env\nclientes/\n' > "$dst/.gitignore"
echo "Listo: $dst"
