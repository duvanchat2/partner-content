"""Pruebas del servicio de Meta con la Graph API simulada (sin red)."""
import base64
import json
from urllib.parse import parse_qs, urlparse

import httpx
import pytest

fastapi = pytest.importorskip("fastapi")
pytest.importorskip("cryptography")
from fastapi.testclient import TestClient  # noqa: E402

from meta_api import vault  # noqa: E402
from meta_api.config import load  # noqa: E402
from meta_api.graph import Graph  # noqa: E402
from meta_api.main import Ctx, create_app  # noqa: E402
from meta_api.store import Store  # noqa: E402

ENV = {"META_APP_ID": "123", "META_APP_SECRET": "sec", "META_REDIRECT_URI": "https://x.test/meta/callback",
       "TOKEN_KEY": base64.b64encode(b"k" * 32).decode(), "SERVICE_SECRET": "svc"}


class FakeMeta:
    def __init__(self):
        self.calls = []
        self.status = ["IN_PROGRESS", "FINISHED"]
        self.token_ok = True

    def __call__(self, req: httpx.Request):
        q = parse_qs(urlparse(str(req.url)).query)
        path = req.url.path.split("/v25.0", 1)[-1]
        body = parse_qs(req.content.decode()) if req.content else {}
        self.calls.append((req.method, path, q, body))
        if "access_token" in q:
            assert q.get("appsecret_proof"), "toda llamada con token lleva appsecret_proof"
            if not self.token_ok:
                return httpx.Response(400, json={"error": {"message": "Token vencido", "code": 190}})
        def J(d):
            return httpx.Response(200, json=d)
        if path == "/oauth/access_token":
            return J({"access_token": "LONG" if "fb_exchange_token" in q else "SHORT", "expires_in": 5184000})
        if path == "/me/accounts":
            return J({"data": [{"id": "PAGE1", "name": "Dra Laura", "access_token": "PAGETOK",
                                "instagram_business_account": {"id": "IG1", "username": "dralaura"}}]})
        if path == "/IG1/media" and req.method == "POST":
            return J({"id": "CONT1"})
        if path == "/CONT1":
            return J({"status_code": self.status.pop(0) if self.status else "FINISHED"})
        if path == "/IG1/media_publish":
            return J({"id": "MEDIA9"})
        if path == "/MEDIA9":
            return J({"permalink": "https://www.instagram.com/reel/abc/"})
        if path == "/IG1":
            return J({"username": "dralaura", "followers_count": 1200, "follows_count": 10, "media_count": 3})
        if path == "/IG1/media":
            return J({"data": [{"id": "M1", "media_product_type": "REELS", "media_type": "VIDEO", "like_count": 50,
                                "comments_count": 4, "permalink": "https://www.instagram.com/reel/m1/"}]})
        if path == "/M1/insights":
            return J({"data": [{"name": "reach", "values": [{"value": 900}]}, {"name": "saved", "values": [{"value": 30}]}]})
        if path == "/me":
            return J({"id": "U"})
        return httpx.Response(404, json={"error": {"message": "no simulado " + path}})


@pytest.fixture
def env(tmp_path):
    s = load(dict(ENV, MEDIA_DIR=str(tmp_path / "media"), MEDIA_BASE="https://x.test/creatoros-media"))
    fake = FakeMeta()
    g = Graph(s.graph, s.app_secret, httpx.Client(transport=httpx.MockTransport(fake)), sleep=lambda *_: None)
    ctx = Ctx(s, Store(str(tmp_path / "m.db")), g)
    return TestClient(create_app(ctx)), ctx, fake


def key(cid):
    return {"X-CreatorOS-Key": vault.service_key("svc", cid)}


def conectar(client, cid="demo"):
    r = client.get("/meta/connect", params={"cid": cid, "k": vault.service_key("svc", cid)}, follow_redirects=False)
    assert r.status_code == 307
    state = parse_qs(urlparse(r.headers["location"]).query)["state"][0]
    assert "instagram_content_publish" in parse_qs(urlparse(r.headers["location"]).query)["scope"][0]
    return client.get("/meta/callback", params={"state": state, "code": "CODE"})


def test_conectar_descubre_cuentas_y_cifra(env):
    client, ctx, _ = env
    r = conectar(client)
    assert r.status_code == 200 and "Listo" in r.text
    redes = client.get("/v1/demo/redes", headers=key("demo")).json()["redes"]
    assert redes["instagram"]["estado"] == "conectada" and redes["instagram"]["cuenta"] == "@dralaura"
    assert redes["facebook"]["cuenta"] == "Dra Laura"
    raw = ctx.store.account("demo", "instagram")["token_enc"]
    assert "PAGETOK" not in raw and vault.decrypt(ctx.s.token_key, raw) == "PAGETOK"


def test_clave_y_state_invalidos(env):
    client, _, _ = env
    assert client.get("/v1/demo/redes", headers=key("otro")).status_code == 401
    assert client.get("/meta/connect", params={"cid": "demo", "k": "malo"}).status_code == 400
    assert client.get("/meta/callback", params={"state": "x.y", "code": "c"}).status_code == 400


def test_publicar_reel_espera_y_no_duplica(env):
    client, _, fake = env
    conectar(client)
    body = {"id_pieza": "p1", "red": "instagram", "tipo": "reel", "texto": "Hola", "media": ["https://cdn.test/v.mp4"]}
    r = client.post("/v1/demo/publicar", json=body, headers=key("demo")).json()
    assert r == {"ok": True, "repetido": False, "external_id": "MEDIA9", "url": "https://www.instagram.com/reel/abc/"}
    n = len(fake.calls)
    r2 = client.post("/v1/demo/publicar", json=body, headers=key("demo")).json()
    assert r2["repetido"] is True and len(fake.calls) == n


def test_publicar_exige_https_y_conexion(env):
    client, _, _ = env
    body = {"id_pieza": "p2", "red": "instagram", "tipo": "imagen", "media": ["https://cdn.test/a.jpg"]}
    assert client.post("/v1/demo/publicar", json=body, headers=key("demo")).status_code == 409
    conectar(client)
    body["media"] = ["http://inseguro/a.jpg"]
    assert client.post("/v1/demo/publicar", json=body, headers=key("demo")).status_code == 422


def test_token_invalido_marca_sesion_caida(env):
    client, _, fake = env
    conectar(client)
    fake.token_ok = False
    r = client.get("/v1/demo/metricas", params={"red": "instagram"}, headers=key("demo"))
    assert r.status_code == 409
    assert client.get("/v1/demo/redes", headers=key("demo")).json()["redes"]["instagram"]["estado"] == "sesion_caida"


def test_metricas_instagram_con_reels(env):
    client, _, _ = env
    conectar(client)
    d = client.get("/v1/demo/metricas", params={"red": "instagram"}, headers=key("demo")).json()
    assert d["seguidores"] == 1200 and d["fuente"] == "api"
    p = d["posts"][0]
    assert p["tipo"] == "reel" and p["alcance"] == 900 and p["guardados"] == 30 and p["url"].startswith("https://")


def test_desconectar_olvida(env):
    client, ctx, _ = env
    conectar(client)
    assert client.delete("/v1/demo/redes/instagram", headers=key("demo")).json()["estado"] == "sin_conectar"
    assert ctx.store.account("demo", "instagram") is None


def test_renovar_admin(env):
    client, _, fake = env
    conectar(client)
    assert client.post("/interno/renovar").status_code == 401
    fake.token_ok = False
    r = client.post("/interno/renovar", headers={"X-CreatorOS-Admin": vault.service_key("svc", "__admin__")}).json()
    assert r["sesiones_caidas"] == 2


def test_subir_media_y_limpiar(env, tmp_path):
    import os
    import time as _t
    client, ctx, _ = env
    r = client.post("/v1/demo/media", headers=key("demo"), files={"archivo": ("a.jpg", b"\xff\xd8\xff" + b"0" * 100, "image/jpeg")})
    d = r.json()
    assert r.status_code == 200 and d["url"].startswith("https://x.test/creatoros-media/demo/") and d["url"].endswith(".jpg")
    f = os.path.join(ctx.s.media_dir, "demo", d["url"].rsplit("/", 1)[1])
    assert os.path.exists(f)
    assert client.post("/v1/demo/media", headers=key("demo"), files={"archivo": ("a.txt", b"x", "text/plain")}).status_code == 415
    assert client.post("/v1/demo/media", headers=key("otro"), files={"archivo": ("a.jpg", b"x", "image/jpeg")}).status_code == 401
    viejo = _t.time() - 49 * 3600
    os.utime(f, (viejo, viejo))
    r = client.post("/interno/renovar", headers={"X-CreatorOS-Admin": vault.service_key("svc", "__admin__")}).json()
    assert r["archivos_borrados"] == 1 and not os.path.exists(f)


def test_clave_de_conectar_no_sirve_para_publicar(env):
    client, _, _ = env
    ck = vault.connect_key("svc", "demo")
    r = client.get("/meta/connect", params={"cid": "demo", "k": ck}, follow_redirects=False)
    assert r.status_code == 307
    assert client.get("/v1/demo/redes", headers={"X-CreatorOS-Key": ck}).status_code == 401


def test_paginas_legales(env):
    client, _, _ = env
    for p in ("privacy", "terms", "data-deletion"):
        r = client.get("/legal/" + p)
        assert r.status_code == 200 and "Creator OS" in r.text and "{CORREO}" not in r.text
    assert client.get("/legal/otra").status_code == 404


def test_los_permisos_por_defecto_son_los_6_que_se_piden_a_meta():
    from meta_api.config import DEFAULT_SCOPES
    assert set(DEFAULT_SCOPES) == {"instagram_basic", "instagram_content_publish", "instagram_manage_insights",
                                   "pages_show_list", "pages_read_engagement", "pages_manage_posts"}
