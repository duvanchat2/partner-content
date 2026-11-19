"""AssemblyAI con un servidor simulado: nunca se llama a la red real."""
import dataclasses
import json

import httpx
import pytest

from app.transcribe import assemblyai as aai
from app.transcribe.assemblyai import (
    AssemblyAITranscriber,
    TranscriberConfigError,
    TranscriberUpstreamError,
)


@pytest.fixture
def fake_audio(monkeypatch):
    monkeypatch.setattr(aai, "extract_audio", lambda video, dest: dest.write_bytes(b"RIFFfake"))


def _transport(calls, final=None):
    final = final or {
        "status": "completed", "language_code": "es", "audio_duration": 3.5,
        "words": [
            {"text": "Hola", "start": 120, "end": 480},
            {"text": "mundo", "start": 500, "end": 1010},
        ],
    }
    polls = {"n": 0}

    def handler(req: httpx.Request) -> httpx.Response:
        calls.append((req.method, req.url.path))
        assert req.headers["authorization"] == "clave-de-prueba"
        if req.url.path == "/v2/upload":
            return httpx.Response(200, json={"upload_url": "https://cdn.test/a"})
        if req.url.path == "/v2/transcript" and req.method == "POST":
            assert json.loads(req.content)["language_code"] == "es"
            return httpx.Response(200, json={"id": "t1"})
        if req.method == "DELETE":
            return httpx.Response(200, json={})
        polls["n"] += 1
        if polls["n"] == 1:
            return httpx.Response(200, json={"status": "processing"})
        return httpx.Response(200, json=final)

    return httpx.MockTransport(handler)


def _make(settings, transport):
    s = dataclasses.replace(settings, assemblyai_api_key="clave-de-prueba")
    return AssemblyAITranscriber(s, client=httpx.Client(transport=transport), poll_interval_s=0)


def test_devuelve_el_mismo_formato_que_whisper(settings, fake_audio, tmp_path):
    calls = []
    t = _make(settings, _transport(calls))
    out = t.transcribe(tmp_path / "v.mp4")
    assert out["words"] == [
        {"word": "Hola", "start": 0.12, "end": 0.48},
        {"word": "mundo", "start": 0.5, "end": 1.01},
    ]
    assert out["duration_s"] == 3.5 and out["language"] == "es"
    assert set(out["timing"]) == {"extract_s", "model_load_s", "transcribe_s", "total_s"}


def test_borra_la_transcripcion_remota_y_los_temporales(settings, fake_audio, tmp_path):
    calls = []
    _make(settings, _transport(calls)).transcribe(tmp_path / "v.mp4")
    assert ("DELETE", "/v2/transcript/t1") in calls
    assert list((settings.work_dir / "jobs").iterdir()) == []


def test_sin_clave_falla_con_mensaje_claro(settings, tmp_path):
    t = AssemblyAITranscriber(settings)  # api key vacia
    with pytest.raises(TranscriberConfigError):
        t.transcribe(tmp_path / "v.mp4")


def test_error_de_assemblyai_se_reporta_y_limpia(settings, fake_audio, tmp_path):
    calls = []
    t = _make(settings, _transport(calls, final={"status": "error", "error": "audio corrupto"}))
    with pytest.raises(TranscriberUpstreamError, match="audio corrupto"):
        t.transcribe(tmp_path / "v.mp4")
    assert list((settings.work_dir / "jobs").iterdir()) == []
    assert ("DELETE", "/v2/transcript/t1") in calls
