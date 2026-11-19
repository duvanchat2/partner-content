from functools import lru_cache

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from app.config import Settings, get_settings
from app.media import resolve_video
from app.security import require_api_key
from app.transcribe.assemblyai import (
    AssemblyAITranscriber,
    TranscriberConfigError,
    TranscriberUpstreamError,
)
from app.transcribe.service import AudioExtractionError, Transcriber

router = APIRouter()


@lru_cache
def get_transcriber() -> Transcriber | AssemblyAITranscriber:
    """Elige el motor segun TRANSCRIBER en el .env (por defecto faster-whisper)."""
    s = get_settings()
    if s.transcriber == "assemblyai":
        return AssemblyAITranscriber(s)
    if s.transcriber != "whisper":
        raise ValueError(f"TRANSCRIBER debe ser 'whisper' o 'assemblyai', no '{s.transcriber}'")
    return Transcriber(s)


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
    except TranscriberConfigError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except TranscriberUpstreamError as e:
        raise HTTPException(status_code=502, detail=str(e))
