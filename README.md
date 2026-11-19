# Partner Content: taller de edicion

Servicio que transcribe, corta, pone subtitulos, mezcla musica y renderiza video.
Es codigo determinista, sin IA de pago. Corre en un VPS Linux con Docker.

> Estado: semana 1, en construccion. Hecho: servidor base, transcripcion, plantillas y script de
> medicion. Pendiente: render (`POST /render`), que espera los archivos de Dylan (LUT, musica, fuente,
> clips.json). Hasta entonces los LUT y la musica de Kenny figuran como `assets_faltantes`.

## Plantillas de estilo

Todo el estilo vive en `templates/<nombre>.yaml`; el codigo no lleva ningun valor de estilo y el
esquema (`app/templates/schema.py`) no tiene valores por defecto: un campo faltante es un error.
Cada cliente tiene su propia plantilla con su identidad. `kenny.yaml` es solo una de ellas; el LUT
(solo para material S-Log3) y la regla de corte son parametros de cada plantilla.

- `GET /templates`: lista las plantillas.
- `GET /templates/{nombre}`: la plantilla validada y los archivos que aun faltan (`assets_faltantes`).

## Medicion

Con la API levantada y un video en `media/`:

```bash
python scripts/medir.py --video entrevista-20min.mp4 --salida medicion.json
# con render por clip (cuando exista /render):
python scripts/medir.py --video entrevista-20min.mp4 --recetas clips.json --clips C1138 C1140
```

Informa tiempo de transcripcion (y cuantas veces el tiempo real), tiempo de render por clip, y CPU
y RAM. Por defecto mide el sistema completo, pensado para correrlo en el propio VPS; con
`--contenedor NOMBRE` mide solo ese contenedor. Si la API tiene clave, exportala en `PARTNER_API_KEY`.

### Tiempos medidos

**Pendiente:** el video de 20 min de Kenny en el VPS. Todo lo de abajo se midio en el PC de Duvan
(Docker Desktop en Windows, 8 CPU, 15,7 GB), no en el VPS, y con un solo clip real (C1139, 19,5 s,
4K 29,97 fps H.264 4:2:2 10 bits).

| Medicion (19 nov 2026) | Resultado |
|---|---|
| Transcripcion faster-whisper `small` int8 | 19,9 a 21,7 s = 1,02x a 1,11x el tiempo real (modelo ya cargado) |
| Carga del modelo, primera llamada con el modelo en cache | 8,5 s |
| CPU / RAM durante la transcripcion | pico 430-456 % de un nucleo, RAM pico 551-590 MB |
| Render de C1139 (16,84 s de clip) | 93 a 150 s (5,5x a 9x el clip), casi todo en la pasada de video |
| Pasada de audio del render (3 intentos de volumen) | 7,5 a 11,9 s |

Con faster-whisper, un video de 20 min tardaria mas de 20 min en transcribirse. Para acortarlo, o
para mejorar la ortografia de los subtitulos (Whisper escribio «enseñan», «un decaerse muerto»,
«no le parece» donde Dylan tiene «enseñaron», «donde caerse», «no le preste»), usa
`TRANSCRIBER=assemblyai`. Esa ruta esta probada solo con un servidor simulado, no con la API real.

## Endpoints

- `GET /health`: estado del servicio (siempre abierto).
- `POST /transcribe`: body `{"video": "ruta", "language": "es"}`. La ruta es relativa a `MEDIA_DIR`
  (o absoluta dentro de ella). Devuelve palabras con tiempos y cuanto tardo cada etapa:

```json
{"language": "es", "duration_s": 6.83,
 "words": [{"word": "Hola,", "start": 0.0, "end": 0.28}],
 "timing": {"extract_s": 1.1, "model_load_s": 0.0, "transcribe_s": 19.43, "total_s": 21.63}}
```

`model_load_s` solo es mayor que 0 en la primera llamada (carga el modelo; la primera vez
tambien lo descarga). Si `API_KEY` esta definida en `.env`, hay que enviar el header `X-API-Key`.

Tiempos medidos: ver «Tiempos medidos» arriba.

Motor: `TRANSCRIBER=whisper` (por defecto, CPU, gratis) o `TRANSCRIBER=assemblyai` (de pago; envia solo
el audio extraido y borra la transcripcion de sus servidores al terminar; clave en `ASSEMBLYAI_API_KEY`).

- `POST /render`: body `{"video": "C1139.MP4", "receta": {...}, "plantilla": "kenny", "palabras": [...]}`.
  `receta` es una entrada de `clips.json`; `palabras` es opcional (`[[palabra, inicio, fin], ...]`; si
  falta, se transcribe con el motor configurado). Devuelve el MP4 (`video/mp4`) y, en el header
  `X-Render-Info`, la duracion, las piezas, los tiempos por etapa, el volumen final (`lufs_final`) y el
  pico (`pico_dbtp`). El video no se conserva: los temporales se borran al enviar la respuesta.

Campos de receta soportados: `nombre`, `keep`, `piezas`, `cx`, `reglas` (`respiro` o `v1`),
`sin_huecos`, `tope`, `piso`, `musica`, `mus_off`, `mus_lufs`, `fix`, `wfix`, `saltos`, `minus`,
`margen_v`, `fps`, `mejorada` (ruta del .wav dentro de `MEDIA_DIR`), `voz_I`, `limitar_voz`, `slog`.
Todo lo demas (`guion`, `pausa`, `seek`, `rt`, `cy`, `cy_kf`, `noautorotate`, `grade`, `subs_aparte`,
`aai_rango`) responde 422: no se ignora en silencio. El `grade` esta prohibido desde el 17 nov.

### Comparacion con C1139 (MP4 del Mac de Dylan)

| | Dylan (Mac) | Taller (Docker) |
|---|---|---|
| Duracion | 16,913 s | 16,900 s |
| Volumen integrado | −15,1 LUFS | −15,2 LUFS |
| Rango de volumen | 3,8 LU | 3,4 LU (3,9 sin voz mejorada) |
| Pico | −1,8 dBFS | −1,6 dBFS |
| Imagen (SSIM, 1.0 = igual) | | 0,98 |

El encuadre, el color y la posicion y el tamano de los subtitulos coinciden a la vista. La
comparacion no es bit a bit: cambian el codificador y la version de FFmpeg. El taller usa las
palabras de Dylan en esta prueba para aislar el render de la transcripcion.

## Correrlo

```bash
cp .env.example .env        # ajusta valores; el .env no se sube al repo
mkdir -p media              # pon aqui los videos a procesar (se montan en solo lectura)
docker compose up --build
curl http://127.0.0.1:8000/health
```

Respuesta esperada: `{"status":"ok","ffmpeg":true}`.

## Desarrollo local (sin Docker)

```bash
python -m venv .venv && . .venv/bin/activate   # en Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
uvicorn app.main:app --reload
```

## Reglas del proyecto

- Sin secretos en el codigo: claves y rutas van en `.env`.
- Los videos no se quedan en el servidor: los temporales se borran al terminar cada trabajo,
  con un borrado de respaldo a las 24 h.
- Esta semana no hay IA ni conexion con Drive. Solo el taller.
