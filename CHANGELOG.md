# Creator OS · Cambios por versión

Cada versión de la plantilla (plataforma, agentes, plugin y motor). La versión vive en
`plugin/.claude-plugin/plugin.json`. A los clientes les llega con `/creator-os:actualizar`.

**Cómo se sube una versión:** 1) los cambios entran a `main` por PR; 2) se sube `version` en `plugin.json`
(0.2.0 → 0.3.0 si hay algo nuevo; 0.2.0 → 0.2.1 si solo es un arreglo); 3) se anota aquí en lenguaje simple;
4) se crea la *release* en GitHub con el mismo número; 5) se actualiza a los clientes y se anota en `docs/creator-os/CLIENTES.md`.

## Sin publicar
- Instalador de doble clic: `instalador/Instalar Creator OS.bat` (Windows) y `.command` (Mac/Linux). Revisa Python y ffmpeg, crea `.venv`, instala y elige la transcripción (Whisper o AssemblyAI) en `creator-os.env`.
- El motor (`app.cli`) lee `creator-os.env` sin pisar variables ya definidas.
- `/creator-os:respaldo`: respalda y restaura los datos de un cliente en JSON.
- Documentos: `MANUAL-PARTNERS.md` y `PRUEBAS-RONDA.md`.

## 0.2.0 · 25-11-2026 (primera versión para clientes)
**Nuevo**
- Plataforma con la marca de cada cliente: un solo cliente, colores y agentes desde su base de datos.
- **Taller de video**: pedir videos editados y aprobarlos o pedir cambios con la vista previa.
- **Antes de empezar**: muestra si están listos el MD, el plugin, el paquete de edición y la oficina.
- **Recorrido guiado** de 8 pasos, con botón para saltarlo.
- **Rutinas** configurables desde la plataforma.
- 17 agentes conectados al MD del cliente (Director creativo, Project manager, Calidad, Estratega, Referenciador, Viralidad, Analizador, Actualizaciones, Banco de ideas, Guionista, Historias, Editor, Carruseles, Diseñador, Gerente de redes, Community y Director), más el Guía.
- Agentes de oficina con Chrome: Referenciador, Analizador y Community (sin probar todavía con Instagram real).
- Motor de edición local (Mac y Windows): transcribir, cortar, subtitular y vista previa.
- Plugin con `/creator-os:instalar`, `/creator-os:ronda` y `/creator-os:actualizar`.
- `marca.json` se arma solo desde el MD (`scripts/marca_desde_md.py`).

**Arreglos**
- La plataforma ya no se cae al leer los agentes de la base de datos (los entrega de solo lectura).

## 0.1.0 · 23-11-2026
- Esqueleto del plugin e inventario de agentes (uso interno).
