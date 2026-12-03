"""Cifrado de tokens (AES-256-GCM) y firmas HMAC para claves de servicio y el state de OAuth."""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import time

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def encrypt(key: bytes, plain: str) -> str:
    iv = os.urandom(12)
    ct = AESGCM(key).encrypt(iv, plain.encode(), None)
    return base64.b64encode(iv).decode() + ":" + base64.b64encode(ct).decode()


def decrypt(key: bytes, blob: str) -> str:
    iv_b, ct_b = blob.split(":", 1)
    return AESGCM(key).decrypt(base64.b64decode(iv_b), base64.b64decode(ct_b), None).decode()


def service_key(secret: str, cid: str) -> str:
    """Clave que la oficina del cliente usa para llamar al servicio. Se entrega al instalar."""
    return hmac.new(secret.encode(), ("cliente:" + cid).encode(), hashlib.sha256).hexdigest()


def connect_key(secret: str, cid: str) -> str:
    """Clave SOLO para abrir el permiso de Meta (va en el botón Conectar). No sirve para publicar ni leer."""
    return hmac.new(secret.encode(), ("conectar:" + cid).encode(), hashlib.sha256).hexdigest()[:32]


def check_connect_key(secret: str, cid: str, given: str | None) -> bool:
    return bool(given) and hmac.compare_digest(connect_key(secret, cid), given)


def check_service_key(secret: str, cid: str, given: str | None) -> bool:
    return bool(given) and hmac.compare_digest(service_key(secret, cid), given)


def appsecret_proof(app_secret: str, token: str) -> str:
    return hmac.new(app_secret.encode(), token.encode(), hashlib.sha256).hexdigest()


def sign_state(secret: str, data: dict, ttl: int = 900) -> str:
    body = dict(data, exp=int(time.time()) + ttl)
    raw = base64.urlsafe_b64encode(json.dumps(body, separators=(",", ":")).encode()).decode()
    sig = hmac.new(secret.encode(), raw.encode(), hashlib.sha256).hexdigest()
    return raw + "." + sig


def read_state(secret: str, state: str) -> dict | None:
    try:
        raw, sig = state.rsplit(".", 1)
    except ValueError:
        return None
    good = hmac.new(secret.encode(), raw.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(good, sig):
        return None
    try:
        data = json.loads(base64.urlsafe_b64decode(raw.encode()))
    except ValueError:
        return None
    if data.get("exp", 0) < time.time():
        return None
    return data
