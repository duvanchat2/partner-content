# Partner Content: taller de edicion

Servicio que transcribe, corta, pone subtitulos, mezcla musica y renderiza video.
Es codigo determinista, sin IA de pago. Corre en un VPS Linux con Docker.

> Estado: semana 1, en construccion. Hecho: servidor base. En curso: transcripcion.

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
