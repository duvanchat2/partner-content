"""Configuración por variables de entorno. Ninguna clave va en el repo."""
from __future__ import annotations

import base64
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_id: str
    app_secret: str
    redirect_uri: str
    graph_version: str
    token_key: bytes
    service_secret: str
    db_path: str
    scopes: tuple[str, ...]
    media_dir: str = "/media"
    media_base: str = ""
    media_horas: int = 48

    @property
    def graph(self) -> str:
        return f"https://graph.facebook.com/{self.graph_version}"


DEFAULT_SCOPES = (
    "instagram_basic",
    "instagram_content_publish",
    "instagram_manage_insights",
    "pages_show_list",
    "pages_read_engagement",
    "pages_manage_posts",
)  # sin business_management: el código no lo usa y Meta lo revisa más duro (se puede sumar con META_SCOPES)



def load(env: dict[str, str] | None = None) -> Settings:
    e = os.environ if env is None else env
    missing = [k for k in ("META_APP_ID", "META_APP_SECRET", "META_REDIRECT_URI", "TOKEN_KEY", "SERVICE_SECRET") if not e.get(k)]
    if missing:
        raise RuntimeError("Faltan variables de entorno: " + ", ".join(missing))
    key = base64.b64decode(e["TOKEN_KEY"])
    if len(key) != 32:
        raise RuntimeError("TOKEN_KEY debe ser 32 bytes en base64")
    scopes = tuple(s.strip() for s in e.get("META_SCOPES", ",".join(DEFAULT_SCOPES)).split(",") if s.strip())
    return Settings(
        app_id=e["META_APP_ID"],
        app_secret=e["META_APP_SECRET"],
        redirect_uri=e["META_REDIRECT_URI"],
        graph_version=e.get("META_GRAPH_VERSION", "v25.0"),
        token_key=key,
        service_secret=e["SERVICE_SECRET"],
        db_path=e.get("DB_PATH", "/data/meta.db"),
        scopes=scopes,
        media_dir=e.get("MEDIA_DIR", "/media"),
        media_base=e.get("MEDIA_BASE", "").rstrip("/"),
        media_horas=int(e.get("MEDIA_HORAS", "48")),
    )
