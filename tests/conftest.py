import pytest

from app.config import Settings, get_settings
from app.main import app


@pytest.fixture
def settings(tmp_path):
    media = tmp_path / "media"
    work = tmp_path / "work"
    media.mkdir()
    work.mkdir()
    s = Settings(
        media_dir=media, work_dir=work, templates_dir=tmp_path / "templates", temp_ttl_hours=24,
        whisper_model="tiny", whisper_compute_type="int8",
        whisper_language="es", api_key="",
    )
    app.dependency_overrides[get_settings] = lambda: s
    yield s
    app.dependency_overrides.clear()
