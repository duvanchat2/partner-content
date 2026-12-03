"""API del servicio de Meta. La usan: el cliente (botón Conectar) y la oficina (publicar, métricas)."""
from __future__ import annotations

import html
import os
import re
import time
import uuid
from typing import Literal

from fastapi import Depends, FastAPI, File, Header, HTTPException, Query, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse
from pydantic import BaseModel, Field

from . import meta, vault
from .config import Settings, load
from .graph import Graph, GraphError
from .store import Store

REDES = ("instagram", "facebook")


class Publicar(BaseModel):
    id_pieza: str = Field(min_length=1, max_length=120)
    red: Literal["instagram", "facebook"]
    tipo: Literal["imagen", "carrusel", "reel", "video", "historia", "historia_video", "texto"]
    texto: str = ""
    media: list[str] = []


class Ctx:
    def __init__(self, s: Settings, store: Store, graph: Graph):
        self.s, self.store, self.g = s, store, graph


def create_app(ctx: Ctx | None = None) -> FastAPI:
    app = FastAPI(title="Creator OS · Meta", docs_url=None, redoc_url=None)
    state: dict = {"ctx": ctx}

    def get() -> Ctx:
        if state["ctx"] is None:
            s = load()
            state["ctx"] = Ctx(s, Store(s.db_path), Graph(s.graph, s.app_secret))
        return state["ctx"]

    def autorizado(cid: str, x_creatoros_key: str | None = Header(None), c: Ctx = Depends(get)) -> Ctx:
        if not vault.check_service_key(c.s.service_secret, cid, x_creatoros_key):
            raise HTTPException(401, "Clave de servicio inválida")
        return c

    def pagina(titulo: str, texto: str, ok: bool = True) -> HTMLResponse:
        color = "#3DD9A8" if ok else "#F5A524"
        return HTMLResponse(
            "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width'>"
            f"<title>{html.escape(titulo)}</title><body style='margin:0;min-height:100vh;display:grid;place-items:center;"
            "background:#0B0D12;color:#F4F1EA;font:16px system-ui'><div style='text-align:center;max-width:420px;padding:24px'>"
            f"<div style='font-size:48px;color:{color}'>{'✓' if ok else '!'}</div><h1 style='font-size:22px'>{html.escape(titulo)}</h1>"
            f"<p style='opacity:.8'>{html.escape(texto)}</p></div></body>", status_code=200 if ok else 400)

    LEGAL = {"privacy": "privacy.html", "terms": "terms.html", "data-deletion": "data-deletion.html"}

    @app.get("/legal/{pagina}")
    def legal(pagina: str):
        f = LEGAL.get(pagina)
        if not f:
            raise HTTPException(404, "No existe")
        txt = open(os.path.join(os.path.dirname(__file__), "legal", f), encoding="utf-8").read()
        txt = txt.replace("{CORREO}", html.escape(os.environ.get("LEGAL_CORREO", "correo-pendiente")))
        txt = txt.replace("{EMPRESA}", html.escape(os.environ.get("LEGAL_EMPRESA", "KENNY&CO")))
        return HTMLResponse(txt)

    @app.get("/salud")
    def salud():
        return {"ok": True}

    # ---------- conectar (lo abre el cliente desde Mis redes) ----------
    @app.get("/meta/connect")
    def connect(cid: str, k: str, c: Ctx = Depends(get)):
        if not (vault.check_connect_key(c.s.service_secret, cid, k) or vault.check_service_key(c.s.service_secret, cid, k)):
            return pagina("Enlace no válido", "Vuelve a tocar «Conectar» en tu plataforma.", ok=False)
        st = vault.sign_state(c.s.service_secret, {"cid": cid})
        return RedirectResponse(meta.auth_url(c.s.app_id, c.s.redirect_uri, c.s.graph_version, c.s.scopes, st))

    @app.get("/meta/callback")
    def callback(state: str = "", code: str | None = None, error: str | None = None, c: Ctx = Depends(get)):
        data = vault.read_state(c.s.service_secret, state)
        if not data:
            return pagina("El enlace venció", "Vuelve a tocar «Conectar» en tu plataforma.", ok=False)
        if error or not code:
            return pagina("No se conectó", "Cancelaste el permiso. Puedes intentarlo de nuevo cuando quieras.", ok=False)
        cid = data["cid"]
        try:
            user_token, expires = meta.long_lived_user_token(c.g, c.s.app_id, c.s.app_secret, c.s.redirect_uri, code)
            paginas = meta.discover(c.g, user_token)
        except GraphError as e:
            return pagina("No se pudo conectar", f"Meta respondió: {e}", ok=False)
        if not paginas:
            return pagina("No encontramos tu página", "Elige al menos una página de Facebook al dar el permiso.", ok=False)
        p = next((x for x in paginas if x.get("instagram_business_account")), paginas[0])
        # El token de página que sale de un token de usuario largo no vence; si Meta lo invalida
        # (cambio de clave, permiso quitado), la revisión diaria lo marca como sesión caída.
        exp = None
        c.store.save_account(cid, "facebook", p["id"], p.get("name") or "",
                             vault.encrypt(c.s.token_key, p["access_token"]), exp)
        ig = p.get("instagram_business_account")
        if ig:
            c.store.save_account(cid, "instagram", ig["id"], "@" + (ig.get("username") or ""),
                                 vault.encrypt(c.s.token_key, p["access_token"]), exp)
        redes = "Instagram y Facebook" if ig else "Facebook (tu página no tiene Instagram profesional vinculado)"
        return pagina("¡Listo, conectada!", f"Conectamos {redes}. Ya puedes cerrar esta ventana.")

    # ---------- para la oficina ----------
    @app.get("/v1/{cid}/redes")
    def redes(cid: str, c: Ctx = Depends(autorizado)):
        out = {r: {"estado": "sin_conectar"} for r in REDES}
        for a in c.store.accounts(cid):
            estado = a["estado"]
            if estado == "conectada" and a["expira"] and a["expira"] < time.time() * 1000:
                estado = "sesion_caida"
            out[a["red"]] = {"estado": estado, "cuenta": a["nombre"], "actualizado": a["actualizado"]}
        return {"redes": out}

    @app.delete("/v1/{cid}/redes/{red}")
    def desconectar(cid: str, red: Literal["instagram", "facebook"], c: Ctx = Depends(autorizado)):
        c.store.forget(cid, red)
        return {"ok": True, "red": red, "estado": "sin_conectar"}

    def token_de(c: Ctx, cid: str, red: str):
        a = c.store.account(cid, red)
        if not a:
            raise HTTPException(409, f"{red} no está conectada")
        if a["estado"] != "conectada":
            raise HTTPException(409, f"{red}: hay que volver a entrar")
        return a, vault.decrypt(c.s.token_key, a["token_enc"])

    def caida(c: Ctx, cid: str, red: str, e: GraphError):
        if e.token_invalido:
            c.store.set_state(cid, red, "sesion_caida")
            raise HTTPException(409, f"{red}: hay que volver a entrar")
        raise HTTPException(502, f"Meta: {e}")

    @app.post("/v1/{cid}/publicar")
    def publicar(cid: str, body: Publicar, c: Ctx = Depends(autorizado)):
        ya = c.store.published(cid, body.id_pieza, body.red)
        if ya:
            return {"ok": True, "repetido": True, "external_id": ya["external_id"], "url": ya["permalink"]}
        if body.tipo != "texto" and not body.media:
            raise HTTPException(422, "Falta el archivo (URL pública https)")
        if any(not u.startswith("https://") for u in body.media):
            raise HTTPException(422, "Los archivos deben ser URL públicas https")
        a, tok = token_de(c, cid, body.red)
        try:
            if body.red == "instagram":
                ext = meta.publish_instagram(c.g, a["cuenta_id"], tok, body.tipo, body.texto, body.media)
            else:
                ext = meta.publish_facebook(c.g, a["cuenta_id"], tok, body.tipo, body.texto, body.media)
        except GraphError as e:
            caida(c, cid, body.red, e)
        url = meta.permalink(c.g, body.red, ext, tok)
        c.store.save_published(cid, body.id_pieza, body.red, ext, url)
        return {"ok": True, "repetido": False, "external_id": ext, "url": url}

    @app.get("/v1/{cid}/metricas")
    def metricas(cid: str, red: Literal["instagram", "facebook"] = Query(...), limite: int = Query(25, ge=1, le=50),
                 c: Ctx = Depends(autorizado)):
        a, tok = token_de(c, cid, red)
        try:
            data = (meta.metrics_instagram if red == "instagram" else meta.metrics_facebook)(c.g, a["cuenta_id"], tok, limite)
        except GraphError as e:
            caida(c, cid, red, e)
        data["fuente"] = "api"
        data["al"] = int(time.time() * 1000)
        return data

    # ---------- archivos: la oficina sube aquí lo aprobado y Meta lo descarga por https ----------
    EXT = {"image/jpeg": ".jpg", "image/png": ".png", "video/mp4": ".mp4", "video/quicktime": ".mov"}
    MAX = 1024 * 1024 * 1024  # 1 GB (límite de Meta para reels)

    @app.post("/v1/{cid}/media")
    def subir(cid: str, archivo: UploadFile = File(...), c: Ctx = Depends(autorizado)):
        if not c.s.media_base:
            raise HTTPException(503, "Falta MEDIA_BASE en el servidor")
        ext = EXT.get((archivo.content_type or "").split(";")[0].strip())
        if not ext:
            raise HTTPException(415, "Solo JPG, PNG, MP4 o MOV")
        carpeta = os.path.join(c.s.media_dir, re.sub(r"[^a-zA-Z0-9_-]", "", cid) or "x")
        os.makedirs(carpeta, exist_ok=True)
        nombre = uuid.uuid4().hex + ext
        ruta, total = os.path.join(carpeta, nombre), 0
        with open(ruta, "wb") as f:
            while chunk := archivo.file.read(1024 * 1024):
                total += len(chunk)
                if total > MAX:
                    f.close()
                    os.remove(ruta)
                    raise HTTPException(413, "Archivo muy grande (máx. 1 GB)")
                f.write(chunk)
        return {"ok": True, "url": f"{c.s.media_base}/{os.path.basename(carpeta)}/{nombre}", "bytes": total,
                "vence_horas": c.s.media_horas}

    def limpiar_media(c: Ctx) -> int:
        borrados, limite = 0, time.time() - c.s.media_horas * 3600
        for raiz, _, files in os.walk(c.s.media_dir):
            for n in files:
                f = os.path.join(raiz, n)
                try:
                    if os.path.getmtime(f) < limite:
                        os.remove(f)
                        borrados += 1
                except OSError:
                    pass
        return borrados

    # ---------- mantenimiento (cron diario dentro del contenedor) ----------
    @app.post("/interno/renovar")
    def renovar(x_creatoros_admin: str | None = Header(None), c: Ctx = Depends(get)):
        if not vault.check_service_key(c.s.service_secret, "__admin__", x_creatoros_admin):
            raise HTTPException(401, "No autorizado")
        hechos, caidas = 0, 0
        for a in c.store.accounts():
            if a["estado"] != "conectada":
                continue
            try:
                c.g.call("GET", "/me", vault.decrypt(c.s.token_key, a["token_enc"]), params={"fields": "id"})
                hechos += 1
            except GraphError as e:
                if e.token_invalido:
                    c.store.set_state(a["cid"], a["red"], "sesion_caida")
                    caidas += 1
        return {"revisadas": hechos, "sesiones_caidas": caidas, "archivos_borrados": limpiar_media(c)}

    return app


app = create_app()
