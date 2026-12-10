# Revisión breve para Codex · Creator OS 0.3.34

**Objetivo:** una revisión corta (máximo 1–2 horas) de la integración de la 0.3.34, buscando fallos reales. **No repitas el trabajo de los agentes:** cada parte ya tiene sus pruebas y pasaron (ver abajo). Mira sobre todo **las costuras entre partes**.

## Qué cambió (rama `feat/0334`, comparada con `main`)
- **Plataforma:**
  - Editor manual del Estudio (`Estudio de video.dc.html`).
  - «Ya lo grabé» y aviso de sin cupo (`Creator OS v2.dc.html`, mensajes en `co-motor.js`).
  - Mover publicaciones (`Calendario.dc.html`).
  - Funciones compartidas en `co-motor.js`: `pedirCambiosVideo`, `cambioValido`, `moverPublicacion`, `cupo`, `esSinCupo`, `editarCrudo`.
  - Portada en la tarjeta de Video.
- **Motor (`app/`):**
  - `editar --cambios` y `--guardar-receta` (`render/cambios.py`).
  - Subtítulos de 1 a 3 palabras y zona segura (`render/subs.py`, `templates/schema.py`).
  - Revisiones del corte (`render/revision.py`).
  - Ducking y pico real (`render/mezcla.py`).
  - `portada` (`render/portada.py`).
- **Ronda:** `plugin/skills/ronda-oficina/SKILL.md` (cambios manuales, receta por pieza, portada) y `plugin/agents/editor.md`.
- **Contratos:** `docs/creator-os/CONTRATO-DATOS.md`, sección «0.3.34 · Contratos nuevos».

## Pruebas que ya pasaron (no las repitas salvo para comprobar un hallazgo)
- **Motor:** `pytest tests/ --ignore=tests/e2e` da 167 bien. Hay 2 fallos de `test_medir.py` porque el entorno de prueba no tiene `psutil`; no tiene que ver con este cambio.
- **E2E por parte:**
  - Estudio + manual: 23 bien.
  - Por hacer + cupo + inicio + oficina: 40 bien.
  - Calendario: 10 bien.
  - Notificaciones, tarjetas, acciones y sugerencias (0.3.31–0.3.32): verde.
- **Suite e2e completa de `feat/0334`:** el resultado queda en `tests/e2e/claude-0334-suite.txt` cuando termine.

## Qué revisar (en este orden)
1. **Uniones con conflicto** en `app/render/service.py`, `app/templates/schema.py` y `app/cli.py`. M1/M4 y M2/M3/M5 se hicieron en paralelo y se unieron a mano. Revisa que el orden sea correcto: revisión del corte → cambios manuales → pausas → subtítulos → mezcla → pico. Que las dos rutas (con y sin `--cambios`) usen el mismo gancho, y que no se aplique nada dos veces.
2. **Contrato de los cambios manuales** de punta a punta:
   - la plataforma (`pedirCambiosVideo`, tiempos del clip);
   - el texto de la ronda (`C-<pedido>.json`, `--receta` = la receta guardada de la pieza, `trabajo` en la pieza);
   - el motor (`cambios.py`, pasar del clip al original).
   ¿Coinciden los nombres de los campos y las unidades?
3. **Valores por defecto:** `templates/demo.yaml` y `kenny.yaml` traen ahora `revision` y `audio.ducking_db` y `audio.pico_real_max` activados. ¿Hay un caso común (sin música, sin transcripción, video vertical o 4:3) donde esto rompa o empeore el render?
4. **Seguridad básica:** los textos del cliente (notas, subtítulos, nombres de archivo) se tratan como datos. Nada se ejecuta con ellos ni rompe rutas.
5. Cualquier fallo evidente que veas de paso.

## Qué entregar
Un comentario en el PR (o `docs/creator-os/INFORME-CODEX-0.3.34.md`) con **solo hallazgos**, cada uno con `archivo:línea`, gravedad (alta, media o baja), cómo reproducirlo y el arreglo sugerido. Si no encuentras nada grave, dilo en una línea. No cambies código salvo que un fallo sea alto y el arreglo sea de pocas líneas; en ese caso, un commit aparte («Codex: …»).
