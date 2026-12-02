"""Llamadas a la Graph API de Meta, con appsecret_proof y reintentos ante límites de uso."""
from __future__ import annotations

import time

import httpx

from .vault import appsecret_proof

RATE_CODES = {4, 17, 32, 613}


class GraphError(Exception):
    def __init__(self, msg: str, code: int | None = None, status: int | None = None):
        super().__init__(msg)
        self.code = code
        self.status = status

    @property
    def token_invalido(self) -> bool:
        return self.code == 190


class Graph:
    def __init__(self, base: str, app_secret: str, client: httpx.Client | None = None, sleep=time.sleep):
        self.base = base
        self.app_secret = app_secret
        self.http = client or httpx.Client(timeout=60)
        self.sleep = sleep

    def call(self, method: str, path: str, token: str | None = None, params: dict | None = None,
             data: dict | None = None, base: str | None = None) -> dict:
        p = dict(params or {})
        if token:
            p["access_token"] = token
            p["appsecret_proof"] = appsecret_proof(self.app_secret, token)
        url = (base or self.base) + path
        for intento in range(3):
            r = self.http.request(method, url, params=p, data=data)
            try:
                body = r.json()
            except ValueError:
                body = {}
            if r.status_code < 400 and "error" not in body:
                return body
            err = body.get("error", {}) if isinstance(body, dict) else {}
            code = err.get("code")
            if code in RATE_CODES and intento < 2:
                self.sleep(2 ** intento * 5)
                continue
            raise GraphError(err.get("message") or f"HTTP {r.status_code}", code, r.status_code)
        raise GraphError("Límite de uso de Meta")
