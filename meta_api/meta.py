"""Operaciones de Meta: login, cuentas, publicar y métricas."""
from __future__ import annotations

from urllib.parse import urlencode

from .graph import Graph, GraphError


def auth_url(app_id: str, redirect_uri: str, graph_version: str, scopes, state: str) -> str:
    q = urlencode({"client_id": app_id, "redirect_uri": redirect_uri, "state": state,
                   "scope": ",".join(scopes), "response_type": "code"})
    return f"https://www.facebook.com/{graph_version}/dialog/oauth?{q}"


def long_lived_user_token(g: Graph, app_id: str, app_secret: str, redirect_uri: str, code: str) -> tuple[str, int | None]:
    short = g.call("GET", "/oauth/access_token", params={
        "client_id": app_id, "client_secret": app_secret, "redirect_uri": redirect_uri, "code": code})
    return exchange(g, app_id, app_secret, short["access_token"])


def exchange(g: Graph, app_id: str, app_secret: str, token: str) -> tuple[str, int | None]:
    r = g.call("GET", "/oauth/access_token", params={
        "grant_type": "fb_exchange_token", "client_id": app_id, "client_secret": app_secret,
        "fb_exchange_token": token})
    return r["access_token"], r.get("expires_in")


def discover(g: Graph, user_token: str) -> list[dict]:
    """Páginas que administra quien autorizó, con su cuenta de Instagram profesional (si tiene)."""
    r = g.call("GET", "/me/accounts", user_token, params={
        "fields": "id,name,access_token,instagram_business_account{id,username}", "limit": 50})
    return r.get("data", [])


# ---------- publicar ----------

def _ig_wait(g: Graph, token: str, container: str, tries: int = 30, pause: float = 5) -> None:
    for _ in range(tries):
        st = g.call("GET", f"/{container}", token, params={"fields": "status_code"}).get("status_code")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            raise GraphError(f"Meta no pudo procesar el archivo ({st})")
        g.sleep(pause)
    raise GraphError("Meta tardó demasiado procesando el video")


def publish_instagram(g: Graph, ig_id: str, token: str, tipo: str, caption: str, media: list[str]) -> str:
    if tipo == "carrusel":
        if not 2 <= len(media) <= 10:
            raise GraphError("Un carrusel lleva entre 2 y 10 archivos")
        hijos = []
        for url in media:
            es_video = url.lower().split("?")[0].endswith((".mp4", ".mov"))
            d = {"is_carousel_item": "true", ("video_url" if es_video else "image_url"): url}
            if es_video:
                d["media_type"] = "VIDEO"
            c = g.call("POST", f"/{ig_id}/media", token, data=d)["id"]
            if es_video:
                _ig_wait(g, token, c)
            hijos.append(c)
        cont = g.call("POST", f"/{ig_id}/media", token,
                      data={"media_type": "CAROUSEL", "children": ",".join(hijos), "caption": caption})["id"]
    elif tipo in ("reel", "historia_video"):
        d = {"media_type": "REELS" if tipo == "reel" else "STORIES", "video_url": media[0]}
        if tipo == "reel":
            d.update(caption=caption, share_to_feed="true")
        cont = g.call("POST", f"/{ig_id}/media", token, data=d)["id"]
        _ig_wait(g, token, cont)
    elif tipo == "historia":
        cont = g.call("POST", f"/{ig_id}/media", token, data={"media_type": "STORIES", "image_url": media[0]})["id"]
    elif tipo == "imagen":
        cont = g.call("POST", f"/{ig_id}/media", token, data={"image_url": media[0], "caption": caption})["id"]
    else:
        raise GraphError(f"Tipo no soportado en Instagram: {tipo}")
    return g.call("POST", f"/{ig_id}/media_publish", token, data={"creation_id": cont})["id"]


def publish_facebook(g: Graph, page_id: str, token: str, tipo: str, caption: str, media: list[str]) -> str:
    if tipo == "texto":
        return g.call("POST", f"/{page_id}/feed", token, data={"message": caption})["id"]
    if tipo == "imagen":
        r = g.call("POST", f"/{page_id}/photos", token, data={"url": media[0], "caption": caption})
        return r.get("post_id") or r["id"]
    if tipo == "carrusel":
        fotos = [g.call("POST", f"/{page_id}/photos", token, data={"url": u, "published": "false"})["id"] for u in media]
        data = {"message": caption}
        for i, f in enumerate(fotos):
            data[f"attached_media[{i}]"] = '{"media_fbid":"%s"}' % f
        return g.call("POST", f"/{page_id}/feed", token, data=data)["id"]
    if tipo in ("reel", "video"):
        return g.call("POST", f"/{page_id}/videos", token, data={"file_url": media[0], "description": caption},
                      base=g.base.replace("graph.facebook.com", "graph-video.facebook.com"))["id"]
    raise GraphError(f"Tipo no soportado en Facebook: {tipo}")


def permalink(g: Graph, red: str, external_id: str, token: str) -> str | None:
    try:
        field = "permalink" if red == "instagram" else "permalink_url"
        return g.call("GET", f"/{external_id}", token, params={"fields": field}).get(field)
    except GraphError:
        return None


# ---------- métricas ----------

def metrics_instagram(g: Graph, ig_id: str, token: str, limit: int = 25) -> dict:
    perfil = g.call("GET", f"/{ig_id}", token, params={"fields": "username,followers_count,follows_count,media_count"})
    media = g.call("GET", f"/{ig_id}/media", token, params={
        "fields": "id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count,thumbnail_url,media_url",
        "limit": limit}).get("data", [])
    posts = []
    for m in media:
        reel = m.get("media_product_type") == "REELS"
        names = "reach,saved,shares,views,total_interactions" + (",ig_reels_avg_watch_time" if reel else "")
        ins = {}
        try:
            for it in g.call("GET", f"/{m['id']}/insights", token, params={"metric": names}).get("data", []):
                vals = it.get("values") or [{}]
                ins[it["name"]] = vals[0].get("value", it.get("total_value", {}).get("value"))
        except GraphError:
            pass
        posts.append({
            "id": m["id"], "tipo": "reel" if reel else (m.get("media_type") or "").lower(),
            "texto": (m.get("caption") or "")[:300], "fecha": m.get("timestamp"), "url": m.get("permalink"),
            "miniatura": m.get("thumbnail_url") or m.get("media_url"),
            "me_gusta": m.get("like_count"), "comentarios": m.get("comments_count"),
            "alcance": ins.get("reach"), "guardados": ins.get("saved"), "compartidos": ins.get("shares"),
            "vistas": ins.get("views"), "interacciones": ins.get("total_interactions"),
            "tiempo_medio_ms": ins.get("ig_reels_avg_watch_time"),
        })
    return {"red": "instagram", "cuenta": perfil.get("username"), "seguidores": perfil.get("followers_count"),
            "siguiendo": perfil.get("follows_count"), "publicaciones": perfil.get("media_count"), "posts": posts}


def metrics_facebook(g: Graph, page_id: str, token: str, limit: int = 25) -> dict:
    pag = g.call("GET", f"/{page_id}", token, params={"fields": "name,fan_count,followers_count"})
    data = g.call("GET", f"/{page_id}/posts", token, params={
        "fields": "id,message,created_time,permalink_url,full_picture,shares,reactions.summary(true),comments.summary(true)",
        "limit": limit}).get("data", [])
    posts = [{
        "id": p["id"], "texto": (p.get("message") or "")[:300], "fecha": p.get("created_time"),
        "url": p.get("permalink_url"), "miniatura": p.get("full_picture"),
        "reacciones": (p.get("reactions") or {}).get("summary", {}).get("total_count"),
        "comentarios": (p.get("comments") or {}).get("summary", {}).get("total_count"),
        "compartidos": (p.get("shares") or {}).get("count"),
    } for p in data]
    return {"red": "facebook", "cuenta": pag.get("name"), "seguidores": pag.get("followers_count") or pag.get("fan_count"),
            "posts": posts}
