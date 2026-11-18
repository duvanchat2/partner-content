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

Pendiente: el video de 20 min de Kenny en el VPS. Referencia provisional, con un audio de prueba de
6,8 s en Docker Desktop (Windows, 8 CPU, modelo `small`): 11 a 23 s de transcripcion (1,6x a 3,4x el
tiempo real), RAM pico del contenedor ~700 MB. No es representativo del VPS.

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

Tiempo de referencia (Docker Desktop en Windows, 8 CPU, modelo `small`, int8): 19 s para 6,8 s de
audio. No es representativo del VPS; los tiempos reales se anotan aqui con el script de medicion.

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
