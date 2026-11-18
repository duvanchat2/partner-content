from functools import lru_cache

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.config import Settings, get_settings
from app.media import resolve_video
from app.security import require_api_key
from app.transcribe.service import AudioExtractionError, Transcriber

router = APIRouter()


@lru_cache
def get_transcriber() -> Transcriber:
    return Transcriber(get_settings())


class TranscribeRequest(BaseModel):
    video: str  # ruta dentro de MEDIA_DIR (relativa o absoluta)
    language: str | None = None  # por defecto, WHISPER_LANGUAGE


@router.post("/transcribe", dependencies=[Depends(require_api_key)])
def transcribe(
    req: TranscribeRequest,
    settings: Settings = Depends(get_settings),
    transcriber: Transcriber = Depends(get_transcriber),
) -> dict:
    video = resolve_video(req.video, settings.media_dir)
    try:
        return transcriber.transcribe(video, req.language)
    except AudioExtractionError as e:
        raise HTTPException(status_code=422, detail=f"No se pudo leer el audio: {e}")
