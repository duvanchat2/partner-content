import json
import shutil
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from starlette.background import BackgroundTask

from app.api.transcribe import get_transcriber
from app.config import Settings, get_settings
from app.media import resolve_video
from app.render.receta import Receta
from app.render.service import Renderer, RenderError
from app.security import require_api_key
from app.templates.loader import TemplateError, TemplateNotFound
from app.transcribe.assemblyai import TranscriberConfigError, TranscriberUpstreamError
from app.transcribe.service import AudioExtractionError

router = APIRouter()


class RenderRequest(BaseModel):
    video: str               # ruta dentro de MEDIA_DIR
    receta: Receta           # decisiones del clip (formato clips.json)
    plantilla: str           # nombre de la plantilla (templates/<nombre>.yaml)
    palabras: list | None = None  # opcional: [[palabra, ini, fin], ...]; si falta, se transcribe


def get_renderer(settings: Settings = Depends(get_settings)) -> Renderer:
    return Renderer(settings, lambda video: get_transcriber().transcribe(video))


@router.post("/render", dependencies=[Depends(require_api_key)], response_class=FileResponse)
def render(
    req: RenderRequest,
    settings: Settings = Depends(get_settings),
    renderer: Renderer = Depends(get_renderer),
):
    video = resolve_video(req.video, settings.media_dir)
    try:
        res = renderer.render(video, req.receta, req.plantilla, req.palabras)
    except TemplateNotFound as e:
        raise HTTPException(status_code=404, detail=str(e))
    except (TemplateError, RenderError) as e:
        raise HTTPException(status_code=422, detail=str(e))
    except AudioExtractionError as e:
        raise HTTPException(status_code=422, detail=f"No se pudo leer el audio: {e}")
    except TranscriberConfigError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except TranscriberUpstreamError as e:
        raise HTTPException(status_code=502, detail=str(e))
    return FileResponse(
        res.mp4, media_type="video/mp4", filename=f"{res.nombre}.mp4",
        headers={"X-Render-Info": json.dumps({"duracion_s": res.duracion_s, "piezas": res.piezas, **res.segundos})},
        background=BackgroundTask(shutil.rmtree, res.job, ignore_errors=True),  # el video no se conserva
    )
