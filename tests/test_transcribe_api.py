from dataclasses import replace

from fastapi.testclient import TestClient

from app.api.transcribe import get_transcriber
from app.config import get_settings
from app.main import app


class FakeTranscriber:
    def __init__(self):
        self.calls = []

    def transcribe(self, video, language=None):
        self.calls.append((video, language))
        return {"language": "es", "duration_s": 1.0,
                "words": [{"word": "hola", "start": 0.1, "end": 0.4}],
                "timing": {"extract_s": 0.0, "model_load_s": 0.0, "transcribe_s": 0.1, "total_s": 0.1}}


def _client(fake):
    app.dependency_overrides[get_transcriber] = lambda: fake
    return TestClient(app)


def test_transcribe_devuelve_palabras_y_tiempos(settings):
    (settings.media_dir / "a.mp4").write_bytes(b"x")
    fake = FakeTranscriber()
    r = _client(fake).post("/transcribe", json={"video": "a.mp4"})
    assert r.status_code == 200
    assert r.json()["words"][0]["word"] == "hola"
    assert "total_s" in r.json()["timing"]
    assert fake.calls[0][0] == (settings.media_dir / "a.mp4").resolve()


def test_ruta_fuera_de_media_se_rechaza(settings, tmp_path):
    (tmp_path / "secreto.mp4").write_bytes(b"x")
    c = _client(FakeTranscriber())
    assert c.post("/transcribe", json={"video": "../secreto.mp4"}).status_code == 400
    assert c.post("/transcribe", json={"video": str(tmp_path / "secreto.mp4")}).status_code == 400


def test_video_inexistente_da_404(settings):
    assert _client(FakeTranscriber()).post("/transcribe", json={"video": "no.mp4"}).status_code == 404


def test_con_clave_configurada_exige_x_api_key(settings):
    s = replace(settings, api_key="clave-de-prueba")
    app.dependency_overrides[get_settings] = lambda: s
    (s.media_dir / "a.mp4").write_bytes(b"x")
    c = _client(FakeTranscriber())
    assert c.post("/transcribe", json={"video": "a.mp4"}).status_code == 401
    ok = c.post("/transcribe", json={"video": "a.mp4"}, headers={"X-API-Key": "clave-de-prueba"})
    assert ok.status_code == 200
    assert c.get("/health").status_code == 200  # health siempre abierto


def test_transcribe_json_incluye_el_texto_para_pegar_y_conserva_las_palabras(settings):
    (settings.media_dir / "a.mp4").write_bytes(b"x")
    r = _client(FakeTranscriber()).post("/transcribe", json={"video": "a.mp4"})
    assert r.status_code == 200
    assert r.json()["words"] == [{"word": "hola", "start": 0.1, "end": 0.4}]
    assert r.json()["texto"] == "[00:00.1-00:00.4] hola"


def test_transcribe_formato_texto_devuelve_solo_el_texto_plano(settings):
    (settings.media_dir / "a.mp4").write_bytes(b"x")
    r = _client(FakeTranscriber()).post("/transcribe", json={"video": "a.mp4", "formato": "texto", "decimales": 2})
    assert r.status_code == 200 and r.headers["content-type"].startswith("text/plain")
    assert r.text == "[00:00.10-00:00.40] hola"


def test_transcribe_formato_invalido_da_422(settings):
    (settings.media_dir / "a.mp4").write_bytes(b"x")
    c = _client(FakeTranscriber())
    assert c.post("/transcribe", json={"video": "a.mp4", "formato": "srt"}).status_code == 422
    assert c.post("/transcribe", json={"video": "a.mp4", "decimales": 3}).status_code == 422
