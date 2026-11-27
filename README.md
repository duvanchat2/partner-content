# Partner Content: taller de edicion

Servicio que transcribe, corta, pone subtitulos, mezcla musica y renderiza video.
Es codigo determinista, sin IA de pago. Corre en un VPS Linux con Docker.

> Estado: herramienta INTERNA del equipo durante las fases del programa; no se entrega al cliente.
> Lo que se lleva el cliente son sus fichas (`fichas/`), que corren en su Claude o su ChatGPT.
> Hecho: servidor, transcripcion, plantillas, medicion y render en dos llamadas (`POST /render` + `GET /jobs/{id}`).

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
# con render por clip (POST /render y espera a GET /jobs/{id}):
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
- `POST /transcribe`: body `{"video": "ruta", "language": "es", "formato": "json", "decimales": 1}`. La ruta es
  relativa a `MEDIA_DIR` (o absoluta dentro de ella). Con `formato: "json"` (por defecto) devuelve las palabras con
  tiempos, cuanto tardo cada etapa y `texto`, la transcripcion lista para pegar en Claude o ChatGPT:

```json
{"language": "es", "duration_s": 6.83,
 "words": [{"word": "Hola,", "start": 0.0, "end": 0.28}],
 "texto": "[00:00.0-00:00.3] Hola,",
 "timing": {"extract_s": 1.1, "model_load_s": 0.0, "transcribe_s": 19.43, "total_s": 21.63}}
```

  Con `formato: "texto"` devuelve solo el texto (`text/plain`), una linea por frase con inicio y fin:

```
[00:12.4-00:15.8] Esta es la frase que se dijo.
[00:16.9-00:21.0] Y esta es la siguiente.
```

  Sin perdida hacia `keep` y `piezas`: el inicio se redondea hacia abajo y el fin hacia arriba (con
  `decimales: 1`, decimas; con `2`, centesimas, exacto a las palabras), asi que el intervalo impreso siempre
  contiene a las palabras y nunca recorta una silaba. `keep` y `piezas` salen directo de las marcas de las
  lineas elegidas (`app/transcribe/texto.py`: `parsear` y `a_tramos`). El fin esta en la linea porque con solo el
  inicio no se puede reconstruir `keep`.

`model_load_s` solo es mayor que 0 en la primera llamada (carga el modelo; la primera vez
tambien lo descarga). Si `API_KEY` esta definida en `.env`, hay que enviar el header `X-API-Key`.

Tiempos medidos: ver «Tiempos medidos» arriba.

Motor: `TRANSCRIBER=whisper` (por defecto, CPU, gratis) o `TRANSCRIBER=assemblyai` (de pago; envia solo
el audio extraido y borra la transcripcion de sus servidores al terminar; clave en `ASSEMBLYAI_API_KEY`).

- `POST /render`: body `{"video": "C1139.MP4", "receta": {...}, "plantilla": "kenny", "palabras": [...]}`.
  `receta` es UNA entrada de `clips.json` (formato de Dylan, sin cambios); `palabras` es opcional
  (`[[palabra, inicio, fin], ...]`; si falta, se transcribe con el motor configurado). Valida de inmediato
  (receta, video, plantilla, musica, pausa) y responde **202** con el `job_id`; si algo esta mal, 422 con un
  mensaje claro (`{"detail": "receta.cx: ...", "errores": [{"campo", "mensaje"}]}`) o 404 si la plantilla no existe.
- `GET /jobs/{id}`: estado (`en_cola`, `en_marcha`, `listo`, `error`), `info` (duracion, tiempos por etapa,
  `lufs_final`, `pico_dbtp`), `advertencias` y, si esta listo, `descarga`.
- `GET /jobs/{id}/download`: el MP4 (`video/mp4`). Los temporales (el MP4 y `job.json`) se borran a las
  `TEMP_TTL_HOURS` (24 h); despues, 404. Todas piden `X-API-Key` si `API_KEY` esta definida (solo `/health` es abierto).

```bash
curl -s -H "X-API-Key: $KEY" -X POST localhost:8000/render -H 'Content-Type: application/json'   -d '{"video":"C1139.MP4","plantilla":"kenny","receta":{"nombre":"x","keep":[[1.1,4.3]],"pausa":[[4.3,0.6]]}}'
curl -s -H "X-API-Key: $KEY" localhost:8000/jobs/<job_id>
curl -s -H "X-API-Key: $KEY" -o clip.mp4 localhost:8000/jobs/<job_id>/download
```

**Como corta.** La energia de la voz se mide cada 10 ms (ventana de 30 ms). Cada corte se ajusta al valle de
energia mas cercano, dentro de ±0,3 s del tiempo de Whisper (`cortes.radio_valle_s` en la plantilla); no corta
en el tiempo que dice Whisper. Con la regla `respiro` el clip termina 0,8 a 1,0 s despues del final real de la
voz (`final_extra_s` 0,9 ± `respiro_tolerancia_s` 0,1). Si hay un golpe corto (≤ `golpe_max_s`, 0,1 s), luego un
valle y despues la palabra, es un conteo en voz baja y el corte cae en ese valle.

**Color.** Se aplica el LUT de la plantilla. Si el archivo no existe, se renderiza sin LUT, la respuesta trae
una advertencia (`advertencias`) y el trabajo NO falla.

Campos de receta soportados: `nombre`, `keep`, `piezas`, `cx`, `reglas` (`respiro` o `v1`), `pausa`,
`sin_huecos`, `tope`, `piso`, `musica`, `mus_off`, `mus_lufs`, `fix`, `wfix`, `saltos`, `minus`,
`margen_v`, `fps`, `mejorada` (ruta del .wav dentro de `MEDIA_DIR`), `voz_I`, `limitar_voz`, `slog`.
`fix` es `{"mal oido": "correcto"}`; la clave se aplica como expresion regular, asi que evita signos como `?` o `.`.
`pausa` es `[[fin, segundos]]`: agrega ese silencio (el ultimo cuadro se mantiene) tras el corte que contiene `fin`.
Todo lo demas (`guion`, `seek`, `rt`, `cy`, `cy_kf`, `noautorotate`, `grade`, `subs_aparte`,
`aai_rango`) responde 422: no se ignora en silencio. El `grade` esta prohibido desde el 17 nov.

### Comparacion con C1139 (MP4 del Mac de Dylan)

Medida el 19 nov con el corte anterior (antes del ajuste al valle ±0,3 s); no se repitio con el corte nuevo.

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
cp .env.example .env        # pon una API_KEY larga (openssl rand -hex 32): docker compose no arranca sin ella
mkdir -p media              # pon aqui los videos a procesar (se montan en solo lectura)
docker compose up --build
curl http://127.0.0.1:8000/health
```

Respuesta esperada: `{"status":"ok","ffmpeg":true}`. Todo lo demas exige el header `X-API-Key`; con clave definida,
`/docs` y `/openapi.json` quedan apagados. Para subirlo al VPS de Hostinger: ver [DEPLOY.md](DEPLOY.md).

## Instalar en Windows con doble clic

En el PC del cliente, abre `instalar-windows.bat` (en la raiz del repo). Busca Python 3.10+, crea `.venv`,
instala `requirements.txt` dentro de esa carpeta, revisa `ffmpeg`/`ffprobe` (pregunta antes de instalarlos
con winget) y comprueba que el motor responde. Al final muestra una lista con lo que quedo bien y lo que
falta, y deja el registro en `instalar.log`. Para solo revisar, sin crear ni instalar nada:
`instalar-windows.bat -Revisar`.

## Desarrollo local (sin Docker)

```bash
python -m venv .venv && . .venv/bin/activate   # en Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest
uvicorn app.main:app --reload
```

## Motor por comandos (sin servidor)

Lo usa la ronda de la oficina en el PC del cliente. Mismo codigo que la API (`app/render/*`, `app/transcribe/*`).

```bash
python -m app.cli transcribir  --video V.mp4 --salida T.json --texto T.txt   # palabras con tiempos + texto pegable
python -m app.cli editar       --video V.mp4 --receta R.json --plantilla demo --salida OUT.mp4 --transcripcion T.json
python -m app.cli vista-previa --video OUT.mp4 --salida PREV.mp4             # <= 20 MB, <= 720 px de ancho
```

- `editar` valida la receta antes de renderizar (el mismo validador que `scripts/validar_recetas.py`) y no
  renderiza nada si alguna falla. Con varias recetas por clave: `--clave C1` edita una; una carpeta en
  `--salida` las edita todas (`<clave>.mp4`). Sin `--transcripcion`, transcribe el video otra vez.
- Las rutas son locales (no se limita a `MEDIA_DIR`). Plantillas: `TEMPLATES_DIR` o `templates/` del repo.
  Temporales: `WORK_DIR` o la carpeta temporal del sistema; se borran al terminar.
- Sale con 0 si salio bien, 1 si el pedido no se pudo cumplir (con el motivo) y 2 si faltan argumentos.

## Reglas del proyecto

- Sin secretos en el codigo: claves y rutas van en `.env`.
- Los videos no se quedan en el servidor: los temporales se borran al terminar cada trabajo,
  con un borrado de respaldo a las 24 h.
- El taller es interno: no se le entrega al cliente. No hay IA de pago por defecto ni conexion con Drive.
