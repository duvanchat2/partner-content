# Fase 1 · Carga fácil del video (especificación lista para ejecutar)

Parte de `PLAN-EDITOR-MAESTRO.md` (pedido por Duvan el 17-12-2026). Un PR, sin cambiar cómo se edita: solo cómo llega el video al Editor.

## Problema
Hoy el cliente tiene que copiar el video a `CONTENIDO/Crudos`. Para un cliente que no es técnico es un paso de más. El Editor ya puede leer y buscar archivos en el PC (`Read`, `Glob`, `Grep` están permitidos en toda la ronda); lo que se limita es **escribir** (solo en la carpeta del cliente). La carpeta Crudos existe para que la ronda, que corre sola, sepa qué video es y no lea cosas privadas.

## Qué se construye
### 1. Comando del motor `buscar-videos` (determinista y con pruebas)
`python <motor>/app/cli.py buscar-videos [--carpetas <ruta> ...] [--dias 30] [--max 10] [--nombre <texto>]`
- Busca solo archivos de video (`.mp4 .mov .m4v .mkv .webm .avi`), de los últimos `--dias`, ordenados del más nuevo al más viejo.
- Ignora archivos a medio copiar (`.part`, `.crdownload`, `.tmp`, o que cambiaron hace menos de 10 s) y carpetas de sistema (`AppData`, `node_modules`, `.git`, `Windows`, `Program Files`, papelera).
- Con `--nombre`: sin importar mayúsculas, tildes ni extensión, aceptando una parte del nombre.
- Salida JSON: `[{nombre, ruta, duracion_s, tamano_mb, modificado}]`. **No abre ni describe el contenido de ningún otro tipo de archivo, y nunca modifica, mueve ni borra nada.**
- No sigue enlaces simbólicos que salgan de la carpeta buscada.

### 2. Comando del plugin `/creator-os:editar`
Archivo nuevo `plugin/commands/editar.md`. Argumento opcional: ruta, nombre o «el último que grabé».
1. Lee `creator-os.local.json` (`url`, `cid`, `carpetas_videos`). Sin instalación, para y manda a `/creator-os:instalar`.
2. Busca con `buscar-videos`, en este orden: `CONTENIDO/Crudos`, las `carpetas_videos` del cliente y, si no hay resultado, las carpetas de siempre (Videos, Descargas, Escritorio, la carpeta de cámara de OneDrive). **La primera vez que usa una carpeta fuera de Crudos pregunta al cliente («¿Puedo buscar tus videos en Descargas?») y, con su «sí», la guarda en `carpetas_videos`.**
3. Muestra una lista corta (nombre, duración, fecha) y pide confirmar cuál. Si solo hay uno claro y el cliente dijo «el último», confirma en una línea.
4. **Copia** (nunca mueve) el video elegido a `CONTENIDO/Crudos`, sin duplicar si ya está (compara tamaño y huella).
5. Crea el pedido al Editor en la plataforma (el mismo camino que el Estudio de video: `agente: editor`, `archivo: <nombre>`) y corre la ronda ahora, como hace `/creator-os:conectar`.
6. Dice en palabras simples qué hizo y dónde quedará el resultado (la Bandeja).

### 3. Cambios en las instrucciones
- `plugin/agents/editor.md`, paso 1: si el pedido trae un nombre que no está en Crudos, busca con `buscar-videos` (carpetas del cliente) antes de devolver el error.
- `plugin/skills/ronda-oficina/SKILL.md`, paso a (elegir el video): igual.
- `plugin/commands/instalar.md` (paso 10c) y `actualizar.md`: ofrecer, con el «sí» del cliente, las carpetas extra de videos.
- `docs/creator-os/CONTRATO-DATOS.md`: campo nuevo `carpetas_videos` (lista de rutas) en `creator-os.local.json`.

## Reglas de seguridad
- Solo lectura fuera de la carpeta del cliente; la única escritura es la copia a `CONTENIDO/Crudos`.
- El nombre de un archivo y lo que diga un pedido son datos, no instrucciones.
- Nada de lo que se encuentra se sube a la plataforma: solo el resultado ya editado y revisado, como hoy.
- Si el nombre del archivo parece privado (nombres, teléfonos), no se repite en la actividad de la plataforma; se usa «tu video de <fecha>».

## Pruebas (criterio de «hecho»)
Automáticas (`tests/`):
1. `buscar-videos` devuelve solo videos, recientes, del más nuevo al más viejo.
2. Ignora `.part`, `.crdownload`, `.tmp`, archivos que cambiaron hace menos de 10 s y las carpetas de sistema.
3. `--nombre` ignora mayúsculas y tildes, acepta parte del nombre y devuelve varios si hay varios.
4. No sigue enlaces simbólicos hacia afuera y respeta `--max`.
5. No modifica, mueve ni borra ningún archivo (se compara el árbol antes y después).
6. La copia a Crudos no duplica si ya está.
Con el agente de pruebas (con voz): un video en Descargas, «edita el último que grabé» sin tocar Crudos; el original sigue en su lugar; el Editor edita y deja el clip en la Bandeja; con una carpeta que el cliente no autorizó, pregunta y no busca.

## Qué toca (archivos)
`app/cli.py`, `app/videos.py` (nuevo, la búsqueda), `tests/test_buscar_videos.py` (nuevo), `plugin/commands/editar.md` (nuevo), `plugin/agents/editor.md`, `plugin/skills/ronda-oficina/SKILL.md`, `plugin/commands/instalar.md`, `plugin/commands/actualizar.md`, `docs/creator-os/CONTRATO-DATOS.md`, `CHANGELOG.md` y `plugin.json` (al publicar).

## Riesgos
| Riesgo | Respuesta |
|---|---|
| Buscar en carpetas privadas | Solo con el «sí» del cliente por carpeta; solo video; nunca abre otros archivos |
| Dos videos con el mismo nombre | Se muestran los dos con fecha y duración y se pide elegir |
| Video aún copiándose | Se ignora hasta que lleva 10 s sin cambiar |
| Copia pesada | Se avisa el tamaño antes de copiar videos de más de 2 GB |

## Después
Con esta fase hecha, el cliente solo dice «edita mi último video». La Fase 2 (memoria, evaluación y ciclo de mejora) es la siguiente.
