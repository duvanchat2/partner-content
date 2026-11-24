"""Despliegue: la clave va en .env (nunca en el codigo), X-API-Key en todo menos /health, sin secretos en la imagen."""
import re
from pathlib import Path

import pytest
import yaml
from fastapi.testclient import TestClient

from app.config import get_settings
from app.main import crear_app

RAIZ = Path(__file__).resolve().parent.parent


@pytest.fixture
def app_con_clave(monkeypatch):
    monkeypatch.setenv("API_KEY", "clave-de-prueba")
    get_settings.cache_clear()
    yield crear_app()
    get_settings.cache_clear()


def test_todas_las_rutas_exigen_clave_menos_health(app_con_clave):
    c = TestClient(app_con_clave)
    paths = app_con_clave.openapi()["paths"]  # funciona aunque /openapi.json este apagado
    assert set(paths) >= {"/health", "/transcribe", "/render", "/jobs/{job_id}", "/jobs/{job_id}/download", "/templates"}
    for path, metodos in paths.items():
        if path == "/health":
            continue
        url = re.sub(r"\{[^}]+\}", "a" * 32, path)
        for metodo in metodos:
            cuerpo = {"json": {}} if metodo == "post" else {}
            assert c.request(metodo, url, **cuerpo).status_code == 401, (metodo, path)
            assert c.request(metodo, url, headers={"X-API-Key": "otra"}, **cuerpo).status_code == 401, (metodo, path)
    assert c.get("/health").status_code == 200


def test_con_clave_la_documentacion_automatica_queda_apagada(app_con_clave):
    c = TestClient(app_con_clave)
    assert [c.get(u).status_code for u in ("/docs", "/redoc", "/openapi.json")] == [404, 404, 404]


def test_sin_clave_en_desarrollo_la_documentacion_sigue_disponible(monkeypatch):
    monkeypatch.setenv("API_KEY", "")
    get_settings.cache_clear()
    try:
        assert TestClient(crear_app()).get("/openapi.json").status_code == 200
    finally:
        get_settings.cache_clear()


def test_compose_exige_la_clave_y_no_la_trae_escrita():
    texto = (RAIZ / "docker-compose.yml").read_text(encoding="utf-8")
    api = yaml.safe_load(texto)["services"]["api"]
    assert api["env_file"] == ".env"
    assert api["environment"]["API_KEY"].startswith("${API_KEY:?")      # sin clave, compose no arranca
    assert api["ports"] == ["${BIND:-127.0.0.1}:8000:8000"]             # por defecto solo la propia maquina
    assert "./media:/media:ro" in api["volumes"]                        # los videos entran en solo lectura
    assert not re.search(r"[0-9a-fA-F]{32,}", texto)                    # ninguna clave literal


def test_la_imagen_no_lleva_secretos_ni_videos():
    dockerfile = (RAIZ / "Dockerfile").read_text(encoding="utf-8")
    copias = re.findall(r"^COPY\s+(\S+)", dockerfile, flags=re.M)
    assert "requirements.txt" in copias and not any(x in (".env", ".", "media") for x in copias)
    ignore = (RAIZ / ".dockerignore").read_text(encoding="utf-8").split()
    assert {".env", ".git", "media", ".venv"} <= set(ignore)


def test_el_env_no_se_versiona_y_el_ejemplo_no_trae_claves():
    assert ".env" in (RAIZ / ".gitignore").read_text(encoding="utf-8").split()
    ejemplo = dict(l.split("=", 1) for l in (RAIZ / ".env.example").read_text(encoding="utf-8").splitlines()
                   if l and not l.startswith("#") and "=" in l)
    assert ejemplo["API_KEY"] == "" and ejemplo["ASSEMBLYAI_API_KEY"] == ""
    assert ejemplo["BIND"] == "127.0.0.1"


def test_ningun_archivo_del_codigo_lleva_claves_escritas():
    patron = re.compile(r"(api[_-]?key|secret|token)\s*=\s*[\"'][A-Za-z0-9_\-]{16,}[\"']", re.I)
    for f in (RAIZ / "app").rglob("*.py"):
        assert not patron.search(f.read_text(encoding="utf-8")), f
