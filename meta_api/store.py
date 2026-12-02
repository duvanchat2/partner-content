"""Base de datos local (SQLite en un volumen del contenedor)."""
from __future__ import annotations

import sqlite3
import threading
import time
from datetime import datetime, timezone

SCHEMA = """
CREATE TABLE IF NOT EXISTS cuentas(
  cid TEXT NOT NULL, red TEXT NOT NULL, cuenta_id TEXT NOT NULL, nombre TEXT,
  token_enc TEXT NOT NULL, expira INTEGER, estado TEXT NOT NULL, actualizado TEXT NOT NULL,
  PRIMARY KEY(cid, red));
CREATE TABLE IF NOT EXISTS publicaciones(
  cid TEXT NOT NULL, id_pieza TEXT NOT NULL, red TEXT NOT NULL, external_id TEXT, permalink TEXT,
  publicado TEXT NOT NULL, PRIMARY KEY(cid, id_pieza, red));
"""


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def ms_from_now(seconds: int | None) -> int | None:
    return None if not seconds else int((time.time() + seconds) * 1000)


class Store:
    def __init__(self, path: str):
        self.lock = threading.Lock()
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)

    def _w(self, sql: str, args: tuple) -> None:
        with self.lock:
            self.db.execute(sql, args)
            self.db.commit()

    def save_account(self, cid, red, cuenta_id, nombre, token_enc, expira) -> None:
        self._w("INSERT OR REPLACE INTO cuentas VALUES(?,?,?,?,?,?,?,?)",
                (cid, red, cuenta_id, nombre, token_enc, expira, "conectada", now_iso()))

    def account(self, cid: str, red: str):
        return self.db.execute("SELECT * FROM cuentas WHERE cid=? AND red=?", (cid, red)).fetchone()

    def accounts(self, cid: str | None = None):
        if cid is None:
            return list(self.db.execute("SELECT * FROM cuentas"))
        return list(self.db.execute("SELECT * FROM cuentas WHERE cid=?", (cid,)))

    def set_state(self, cid, red, estado, token_enc=None, expira=None) -> None:
        if token_enc is None:
            self._w("UPDATE cuentas SET estado=?, actualizado=? WHERE cid=? AND red=?", (estado, now_iso(), cid, red))
        else:
            self._w("UPDATE cuentas SET estado=?, token_enc=?, expira=?, actualizado=? WHERE cid=? AND red=?",
                    (estado, token_enc, expira, now_iso(), cid, red))

    def forget(self, cid: str, red: str) -> None:
        self._w("DELETE FROM cuentas WHERE cid=? AND red=?", (cid, red))

    def published(self, cid, id_pieza, red):
        return self.db.execute("SELECT * FROM publicaciones WHERE cid=? AND id_pieza=? AND red=?",
                               (cid, id_pieza, red)).fetchone()

    def save_published(self, cid, id_pieza, red, external_id, permalink) -> None:
        self._w("INSERT OR REPLACE INTO publicaciones VALUES(?,?,?,?,?,?)",
                (cid, id_pieza, red, external_id, permalink, now_iso()))
