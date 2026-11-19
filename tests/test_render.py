"""Render: cortes en el silencio, subtitulos, filtros y la ruta completa con un video sintetico."""
import dataclasses
import json
import shutil
import subprocess
import wave
from pathlib import Path

import numpy as np
import pytest
import yaml
from fastapi.testclient import TestClient

from app.config import get_settings
from app.main import app
from app.render import graph, subs
from app.render.cuts import Cortador, calcular_db
from app.render.receta import Receta
from app.templates.loader import load_template

RAIZ = Path(__file__).resolve().parent.parent
TPL = load_template("kenny", RAIZ / "templates")


def _wav(path: Path, segmentos: list[tuple[float, float]], sr: int = 16000):
    """Audio de prueba: (segundos, amplitud). Amplitud 0 = silencio con un ruido muy bajo."""
    rng = np.random.default_rng(0)
    partes = []
    for dur, amp in segmentos:
        n = int(sr * dur)
        if amp == 0:
            partes.append(rng.normal(0, 0.0005, n))
        else:
            partes.append(amp * np.sin(2 * np.pi * 220 * np.arange(n) / sr))
    a = np.concatenate(partes)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((a * 32767).astype(np.int16).tobytes())


# ---------- cortes ----------
def test_respiro_solo_corta_pausas_largas_y_v1_corta_las_cortas(tmp_path):
    wav = tmp_path / "a.wav"
    # voz 2 s, pausa 0,8 s, voz 2 s, pausa 2 s, voz 2 s
    _wav(wav, [(2, .3), (.8, 0), (2, .3), (2, 0), (2, .3)])
    db = calcular_db(wav, TPL.cortes.paso_s)
    keep = [(0.0, 8.8)]
    v1 = Cortador(db, [], TPL.cortes, TPL.cortes.reglas["v1"]).calcular(keep)
    respiro = Cortador(db, [], TPL.cortes, TPL.cortes.reglas["respiro"]).calcular(keep)
    assert len(v1) == 3       # corta las dos pausas
    assert len(respiro) == 2  # solo la de 2 s
    sin = Cortador(db, [], TPL.cortes, TPL.cortes.reglas["respiro"], sin_huecos=True).calcular(keep)
    assert len(sin) == 1      # sin_huecos apaga el corte de pausas


def test_los_cortes_cambian_con_la_plantilla_sin_tocar_codigo(tmp_path):
    wav = tmp_path / "a.wav"
    _wav(wav, [(2, .3), (2, 0), (2, .3)])
    db = calcular_db(wav, TPL.cortes.paso_s)
    base = TPL.cortes.reglas["respiro"]
    larga = base.model_copy(update={"pausa_minima_s": 5.0})
    assert len(Cortador(db, [], TPL.cortes, base).calcular([(0.0, 6.0)])) == 2
    assert len(Cortador(db, [], TPL.cortes, larga).calcular([(0.0, 6.0)])) == 1


# ---------- subtitulos ----------
PALABRAS = [("Hola", 0.0, 0.3), ("a", 0.3, 0.4), ("todos", 0.4, 0.8), ("los", 0.8, 1.0),
            ("que", 1.0, 1.2), ("escuchan", 1.2, 1.7), ("este", 1.7, 1.9), ("mensaje", 1.9, 2.3),
            ("importante", 2.3, 2.9), ("para", 2.9, 3.1), ("hoy.", 3.1, 3.5)]


def test_bloques_respetan_el_maximo_de_caracteres_y_no_terminan_en_articulo():
    r = Receta(piezas=[(0, 3.5)])
    items = subs.bloques(PALABRAS, r.tramos, [(0.0, 3.5)], r, TPL.subtitulos.max_caracteres_bloque)
    assert len(items) >= 2
    assert all(len(t) <= TPL.subtitulos.max_caracteres_bloque + subs.HOLGURA_FINAL for t, _, _ in items)
    assert not any(t.split()[-1].lower() in subs.COLGANTES for t, _, _ in items[:-1])
    assert items[-1][0].endswith(".")


def test_el_estilo_de_los_subtitulos_sale_de_la_plantilla():
    ass = subs.generar_ass([("Hola", 0, 1)], TPL.subtitulos, 1440, 1080)
    assert f"Style: Sub,{TPL.subtitulos.fuente},{TPL.subtitulos.tamano},&H00FFFFFF" in ass
    assert "PlayResX: 1440" in ass and ",2,80,80,170,1" in ass
    grande = TPL.subtitulos.model_copy(update={"tamano": 90, "fuente": "Otra"})
    assert "Style: Sub,Otra,90," in subs.generar_ass([("Hola", 0, 1)], grande, 1440, 1080)


def test_sombra_con_la_transparencia_de_dylan():
    ass = subs.generar_ass([("x", 0, 1)], TPL.subtitulos, 1440, 1080)
    assert "&H64000000" in ass  # BackColour de valor.py


# ---------- filtros ----------
def test_filtro_de_video_usa_los_lut_de_la_plantilla_y_solo_el_ultimo_si_no_es_log():
    luts = ["/t/a.cube", "/t/b.cube"]
    r = Receta(piezas=[(1, 3)])
    s = graph.construir_video([(1, 3)], r, TPL, 2.0, luts, None, None)
    assert s.count("lut3d=") == 2 and "scale=1440:1080" in s and "crop=ih*1440/1080" in s
    s2 = graph.construir_video([(1, 3)], Receta(piezas=[(1, 3)], slog=False), TPL, 2.0, luts, None, None)
    assert s2.count("lut3d=") == 1 and "b.cube" in s2


def test_receta_con_fps_reparte_cuadros_enteros():
    r = Receta(piezas=[(1, 3), (5, 6)], fps="30000/1001")
    s = graph.construir_video([(1, 3), (5, 6)], r, TPL, 3.0, [], None, None)
    assert "trim=start_frame=" in s and "fps=30000/1001" in s


def test_el_limitador_de_audio_no_vuelve_a_subir_la_mezcla():
    r = Receta(piezas=[(1, 3)], musica="m.mp3")
    s = graph.construir_audio([(1, 3)], r, TPL, 2.0, 0.1, None, {"musica": 1}, -15)
    assert "level=false" in s and "limit=0.82" in s  # -1,5 dBTP menos el margen


# ---------- receta ----------
def test_receta_rechaza_campos_no_soportados_y_tramos_invalidos():
    with pytest.raises(ValueError):
        Receta(piezas=[(1, 3)], grade="eq=1")
    with pytest.raises(ValueError):
        Receta(piezas=[(3, 1)])
    with pytest.raises(ValueError):
        Receta()


# ---------- API con un video sintetico ----------
def _ffmpeg_ok() -> bool:
    if not shutil.which("ffmpeg"):
        return False
    f = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout
    return all(x in f for x in (" subtitles ", " loudnorm ", " alimiter ", " lut3d "))


@pytest.fixture
def entorno(settings):
    d = yaml.safe_load((RAIZ / "templates" / "kenny.yaml").read_text(encoding="utf-8"))
    d["color"]["lut"] = []
    settings.templates_dir.mkdir()
    (settings.templates_dir / "musica").mkdir()
    (settings.templates_dir / "kenny.yaml").write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    return settings


def test_render_pide_clave_cuando_esta_configurada(entorno):
    s = dataclasses.replace(entorno, api_key="secreta")
    app.dependency_overrides[get_settings] = lambda: s
    r = TestClient(app).post("/render", json={"video": "x.mp4", "receta": {"piezas": [[0, 1]]}, "plantilla": "kenny"})
    assert r.status_code == 401


def test_render_rechaza_campos_desconocidos_con_422(entorno):
    (entorno.media_dir / "v.mp4").write_bytes(b"x")
    r = TestClient(app).post("/render", json={"video": "v.mp4", "plantilla": "kenny",
                                              "receta": {"piezas": [[0, 1]], "grade": "eq=1"}})
    assert r.status_code == 422


def test_render_plantilla_inexistente_da_404(entorno):
    (entorno.media_dir / "v.mp4").write_bytes(b"x")
    r = TestClient(app).post("/render", json={"video": "v.mp4", "plantilla": "nadie",
                                              "receta": {"piezas": [[0, 1]]}, "palabras": [["a", 0, 1]]})
    assert r.status_code == 404


@pytest.mark.skipif(not _ffmpeg_ok(), reason="FFmpeg con subtitles/loudnorm/alimiter/lut3d no disponible")
def test_render_de_punta_a_punta_devuelve_mp4_y_borra_temporales(entorno, tmp_path):
    video = entorno.media_dir / "v.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i",
                    "testsrc=size=640x480:rate=30:duration=4", "-f", "lavfi", "-i", "sine=frequency=300:duration=4",
                    "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(video)], check=True)
    body = {"video": "v.mp4", "plantilla": "kenny", "receta": {"nombre": "prueba", "piezas": [[0.5, 3.0]]},
            "palabras": [["Hola", 0.6, 0.9], ["mundo.", 1.0, 1.4]]}
    r = TestClient(app).post("/render", json=body)
    assert r.status_code == 200, r.text
    assert r.headers["content-type"] == "video/mp4"
    info = json.loads(r.headers["x-render-info"])
    assert info["piezas"] == 1 and abs(info["duracion_s"] - 2.5) < 0.01
    salida = tmp_path / "o.mp4"
    salida.write_bytes(r.content)
    p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height:format=duration",
                                   "-of", "json", str(salida)], capture_output=True, text=True).stdout)
    assert (p["streams"][0]["width"], p["streams"][0]["height"]) == (1440, 1080)
    assert abs(float(p["format"]["duration"]) - 2.5) < 0.2
    assert list((entorno.work_dir / "jobs").iterdir()) == []  # el video no se conserva
