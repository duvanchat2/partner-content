# Partner Content: taller de edicion

Servicio que transcribe, corta, pone subtitulos, mezcla musica y renderiza video.
Es codigo determinista, sin IA de pago. Corre en un VPS Linux con Docker.

> Estado: semana 1, en construccion. Hecho: servidor base y transcripcion. Pendiente: render, plantilla y medicion.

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
