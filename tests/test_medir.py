import importlib.util
import json
import threading
from argparse import Namespace
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

_spec = importlib.util.spec_from_file_location("medir", Path(__file__).parent.parent / "scripts" / "medir.py")
medir = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(medir)


def test_parse_mem_y_cpu():
    assert medir.parse_mem("1GiB / 7.6GiB") == pytest.approx(1024)
    assert medir.parse_mem("512MiB / 8GiB") == pytest.approx(512)
    assert medir.parse_mem("0B / 0B") == 0
    assert medir.parse_cpu("123.4%") == 123.4


def test_summarize_por_ventana():
    muestras = [(1, 10.0, 100), (2, 50.0, 300), (3, 30.0, 200), (10, 99.0, 999)]
    todo = medir.summarize(muestras)
    assert todo["cpu_pico_pct"] == 99.0 and todo["ram_pico_mb"] == 999
    ventana = medir.summarize(muestras, 1, 3)
    assert ventana == {"muestras": 3, "cpu_pico_pct": 50.0, "cpu_prom_pct": 30.0, "ram_pico_mb": 300, "ram_prom_mb": 200}
    assert medir.summarize([], 0, 1)["muestras"] == 0


class _Stub(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, code, obj):
        raw = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path == "/jobs/abc":
            n = self.server.consultas = getattr(self.server, "consultas", 0) + 1
            self._json(200, {"job_id": "abc", "estado": "listo" if n >= 2 else "en_marcha",
                             "info": {"duracion_s": 16.9}})
        else:
            self._json(200, {"status": "ok"})

    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path == "/transcribe":
            self._json(200, {"language": "es", "duration_s": 100.0, "words": [{"word": "a", "start": 0, "end": 1}],
                             "timing": {"extract_s": 1.0, "model_load_s": 0.0, "transcribe_s": 250.0, "total_s": 251.0}})
        elif self.path == "/render" and getattr(self.server, "con_render", False):
            self._json(202, {"job_id": "abc", "estado": "en_cola", "estado_url": "/jobs/abc"})
        else:
            self._json(404, {"detail": "Not Found"})


@pytest.fixture
def servidor():
    srv = HTTPServer(("127.0.0.1", 0), _Stub)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_port}"
    srv.shutdown()


def test_run_mide_transcripcion_y_avisa_que_render_no_existe(servidor, tmp_path):
    recetas = tmp_path / "clips.json"
    recetas.write_text(json.dumps({"C1": {"nombre": "x", "piezas": [[0, 1]]}}))
    args = Namespace(url=servidor, video="v.mp4", recetas=str(recetas), clips=["C1"], plantilla="kenny",
                     contenedor=None, intervalo=0.05, timeout=30, salida=None)
    res = medir.run(args)
    assert res["transcripcion"]["factor_tiempo_real"] == 2.5
    assert res["render"]["disponible"] is False
    texto = medir.format_report(res)
    assert "2.5x el tiempo real" in texto
    assert "/render todavia no existe" in texto


def test_run_mide_el_render_en_dos_llamadas(tmp_path):
    srv = HTTPServer(("127.0.0.1", 0), _Stub)
    srv.con_render = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        recetas = tmp_path / "clips.json"
        recetas.write_text(json.dumps({"C1": {"nombre": "x", "piezas": [[0, 1]]}}))
        args = Namespace(url=f"http://127.0.0.1:{srv.server_port}", video="v.mp4", recetas=str(recetas), clips=["C1"],
                         plantilla="kenny", contenedor=None, intervalo=0.05, timeout=30, salida=None)
        res = medir.run(args)
        clip = res["render"]["clips"][0]
        assert res["render"]["disponible"] is True and clip["estado"] == "listo" and clip["clip_s"] == 16.9
        assert "| C1 | listo | 16.9 |" in medir.format_report(res)
    finally:
        srv.shutdown()
