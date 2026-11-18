"""Configuracion leida de variables de entorno (.env). Ningun valor sensible va en el codigo."""
import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    media_dir: Path
    work_dir: Path
    templates_dir: Path
    temp_ttl_hours: float
    whisper_model: str
    whisper_compute_type: str
    whisper_language: str
    api_key: str


@lru_cache
def get_settings() -> Settings:
    env = os.environ.get
    return Settings(
        media_dir=Path(env("MEDIA_DIR", "/media")),
        work_dir=Path(env("WORK_DIR", "/work")),
        templates_dir=Path(env("TEMPLATES_DIR", "/srv/templates")),
        temp_ttl_hours=float(env("TEMP_TTL_HOURS", "24")),
        whisper_model=env("WHISPER_MODEL", "small"),
        whisper_compute_type=env("WHISPER_COMPUTE_TYPE", "int8"),
        whisper_language=env("WHISPER_LANGUAGE", "es"),
        api_key=env("API_KEY", ""),
    )
