# Pedido para Codex · Motor de video 0.3.34 (10-12-2026)

Mejorar la calidad del Editor de Creator OS: el motor en Python (`app/`) que corre en el PC del cliente (Windows y Mac) y edita **solo, sin nadie mirando**, dentro de la ronda. Se adaptan ideas del repositorio público `duvanchat2/ai-video-editor` (licencia MIT, autor original Liam Johnston): **adapta, no copies tal cual**. Deja el aviso MIT en la cabecera de cada archivo adaptado.

## Reglas
- **Rama y PR:** `codex/motor-0334`, con base en `feat/0334-base`. **Un commit por tarea** (`M1: …`). Push después de cada uno. El PR queda **en borrador** contra `feat/0334-base`.
- **Solo tocas** `app/`, `templates/`, `tests/test_*.py`, `requirements.txt` y `docs/creator-os/MOTOR-0.3.34.md` (nuevo: qué hiciste y cómo se prueba). **No toques** `plataforma/`, `plugin/`, `instalador/`, `tests/e2e/` ni `docs/creator-os/CONTRATO-DATOS.md`: son de Claude. Si necesitas algo ahí, escríbelo en el PR.
- **No agregues dependencias pesadas.** Vale numpy, scipy si hace falta, Pillow y ffmpeg/ffprobe, que ya se usan. Nada de Node, Remotion ni servicios externos. Todo local.
- Mantén lo que funciona: `transcribir`, `editar`, `vista-previa` y `huella` no cambian sus opciones actuales; solo se agregan.
- Pruebas con **videos sintéticos** generados por ffmpeg dentro de la prueba (tono, silencio, cortes). Nada de videos reales ni datos de clientes: el repo es público.
- Mensajes al usuario en español, cortos. Las líneas `aviso:` que imprime `editar` llegan al cliente.
- Si no alcanza todo, entrega en este orden y di en el PR qué falta.

## Tareas, en orden

### M1 · Aplicar cambios manuales (`editar --cambios <json>`)
El Estudio de video manda cambios con tiempos **del clip entregado** (contrato en `CONTRATO-DATOS.md`, «0.3.34 · Contratos nuevos»):
- `recortar {desde, hasta}`: dejar solo ese tramo.
- `quitar {desde, hasta}`: sacar ese tramo.
- `subtitulo {en, de, a}`: reemplazar la palabra `de` por `a` en el bloque de subtítulo que está en `en`.
- `nota` la ignora el motor; la interpreta el agente.

Hay que pasar los tiempos del clip a tiempos del original con los tramos de la receta (`receta.py`, `cuts.py`), aplicar y volver a renderizar.

**Criterios:**
- Un `quitar` de 2 s en un clip de 30 s deja uno de unos 28 s.
- `recortar` deja solo el tramo pedido.
- Un `subtitulo` cambia solo esa palabra.
- Un tiempo fuera del clip da un error claro, no un traceback.

### M2 · Revisiones del corte (adaptado de `cut`)
- **Microcortes del micrófono:** detectar caídas de 20 a 50 ms en el audio fuente (`find_dropouts`). Si hay, `aviso:` con el segundo, y repararlas si es seguro (`repair_dropout`).
- **No comerse el final de las palabras:** cada tramo termina al menos 20 ms después de la última palabra (usa los tiempos de la transcripción).
- **Saltos de imagen** en las uniones (`join_jumps`): medir la diferencia visual en cada corte y avisar cuando sea brusca.

**Criterios:** las pruebas sintéticas detectan un microcorte insertado, un salto de imagen insertado, y ninguna palabra queda cortada.

### M3 · Música con ducking y control de pico (adaptado de `music`)
- La música baja debajo de la voz (sidechain o envolvente por palabras) y vuelve en las pausas.
- Medición final: volumen integrado según la plantilla (por defecto unos −14 LUFS) y **pico real < −1 dBTP**. Si no cumple, corrige y vuelve a medir.
- Opciones en la plantilla (`templates/*.yaml` + `app/templates/schema.py`): `audio.ducking_db`, `audio.pico_real_max`.

**Criterio:** la prueba mide −14 ±1 LUFS y el pico bajo −1 dBTP.

### M4 · Subtítulos de 2 a 3 palabras (reglas de `captions`)
- Opción de plantilla `subtitulos.palabras_por_bloque` (por ejemplo 3). Si está, manda sobre `max_caracteres_bloque`. Nunca más de 3 palabras por pantalla.
- Que el subtítulo no tape la cara ni quede en la zona que recorta el teléfono: `subtitulos.zona_segura` con márgenes, validado.

**Criterio:** con `palabras_por_bloque: 3`, ningún bloque pasa de 3 palabras y las plantillas actuales (`demo`, `kenny`) siguen dando el mismo resultado si no ponen la opción.

### M5 · Portada del Reel (`cli.py portada`, adaptado de `cover`)
`portada --video <clip> --salida <jpg> [--grid <jpg>] [--transcripcion <json>]`:
- Elige un fotograma de los primeros 3 s (si hay texto del gancho en pantalla, ese; si no, el más nítido con la cara).
- Escribe 1080×1920 JPG y la vista de cuadrícula 360×480 (recorte 3:4 de Instagram).
- Avisa si algo importante queda fuera del recorte. No dibuja nada encima.

**Criterio:** con un video sintético de 9:16 genera los dos archivos con esas medidas.

## Entrega
- PR en borrador con las 5 tareas (o las que alcances) y `docs/creator-os/MOTOR-0.3.34.md` (comandos, opciones nuevas de plantilla, cómo probar, límites).
- `pytest` en verde, incluidas las pruebas actuales (`tests/test_render.py`, `tests/test_cli.py`, `tests/test_templates.py`).
- Claude integra: ronda, agente Editor, plataforma y publicación.
