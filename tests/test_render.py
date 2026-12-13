"""Render: cortes en el silencio, subtitulos, filtros y la ruta completa con un video sintetico."""
import dataclasses
import json
import re
import shutil
import subprocess
import time
import wave
from pathlib import Path

import numpy as np
import pytest
import yaml
from fastapi.testclient import TestClient

from app.cleanup import sweep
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


def _post(c, **extra):
    body = {"video": "v.mp4", "plantilla": "kenny", "receta": {"piezas": [[0, 1]]}, **extra}
    return c.post("/render", json=body)


def test_render_pide_clave_cuando_esta_configurada(entorno):
    s = dataclasses.replace(entorno, api_key="secreta")
    app.dependency_overrides[get_settings] = lambda: s
    c = TestClient(app)
    assert _post(c).status_code == 401
    assert c.get("/jobs/" + "a" * 32).status_code == 401
    assert c.get("/jobs/" + "a" * 32 + "/download").status_code == 401
    assert c.get("/health").status_code == 200  # /health queda abierto


def test_render_rechaza_campos_desconocidos_con_422_y_mensaje_claro(entorno):
    (entorno.media_dir / "v.mp4").write_bytes(b"x")
    r = _post(TestClient(app), receta={"piezas": [[0, 1]], "grade": "eq=1"})
    assert r.status_code == 422
    assert "receta.grade" in r.json()["detail"] and "no soportado" in r.json()["detail"]


def test_render_422_con_receta_invalida_dice_que_campo_y_por_que(entorno):
    (entorno.media_dir / "v.mp4").write_bytes(b"x")
    c = TestClient(app)
    r = _post(c, receta={"keep": [[5, 3]]})
    assert r.status_code == 422 and "receta" in r.json()["detail"] and "final debe ser mayor" in r.json()["detail"]
    r = _post(c, receta={"nombre": "sin tramos"})
    assert r.status_code == 422 and "keep" in r.json()["detail"]
    r = _post(c, receta={"piezas": [[0, 1]], "cx": 2})
    assert r.status_code == 422 and "receta.cx" in r.json()["detail"]
    r = _post(c, receta={"piezas": [[0, 1]], "pausa": [[1, -2]]})
    assert r.status_code == 422 and "pausa" in r.json()["detail"]


def test_la_receta_de_dylan_se_valida_tal_cual():
    r = Receta.model_validate({
        "nombre": "40 LA SUERTE EN MOVIMIENTO", "cx": 0.5, "reglas": "respiro",
        "keep": [[1.05, 8.42], [11.2, 29.9]], "piezas": [[1.05, 8.42], [11.2, 29.9]],
        "pausa": [[29.9, 0.6]], "musica": "Gravitational Forces.mp3", "mus_off": 44, "mus_lufs": -31,
        "fix": {"mal oido": "correcto"}, "sin_huecos": True})
    assert r.pausa == [(29.9, 0.6)] and r.mus_lufs == -31 and r.sin_huecos and r.fix == {"mal oido": "correcto"}
    assert r.tramos == [(1.05, 8.42), (11.2, 29.9)]


def test_render_plantilla_inexistente_da_404(entorno):
    (entorno.media_dir / "v.mp4").write_bytes(b"x")
    assert _post(TestClient(app), plantilla="nadie", palabras=[["a", 0, 1]]).status_code == 404


def test_trabajo_inexistente_o_con_id_raro_da_404(entorno):
    c = TestClient(app)
    assert c.get("/jobs/" + "0" * 32).status_code == 404
    assert c.get("/jobs/..%2F..%2Fetc").status_code == 404
    assert c.get("/jobs/" + "0" * 32 + "/download").status_code == 404


def test_un_trabajo_interrumpido_por_reinicio_se_informa_como_error(entorno):
    job = entorno.work_dir / "jobs" / ("b" * 32)
    job.mkdir(parents=True)
    (job / "job.json").write_text(json.dumps({"job_id": "b" * 32, "estado": "en_marcha", "advertencias": []}))
    d = TestClient(app).get("/jobs/" + "b" * 32).json()
    assert d["estado"] == "error" and "reinici" in d["error"]


# ---------- el corte cae en el valle de energia, no en el tiempo de Whisper ----------
def _db(tmp_path, segmentos):
    wav = tmp_path / "a.wav"
    _wav(wav, segmentos)
    return calcular_db(wav, TPL.cortes.paso_s)


def _en_valle(c: Cortador, t: float) -> bool:
    return bool(c.db[int(round(t / c.step))] < c.th)


def test_el_corte_final_cae_en_el_valle_aunque_whisper_marque_otro_tiempo(tmp_path):
    # voz 0-2 s, silencio 2-4 s. Whisper dice que la ultima palabra termina en 1,8 s (0,2 s antes de la real)
    db = _db(tmp_path, [(2, .3), (2, 0), (1, .3)])
    c = Cortador(db, [("fin.", 1.5, 1.8)], TPL.cortes, TPL.cortes.reglas["respiro"])
    (ini, fin), = c.calcular([(0.0, 1.8)])
    assert _en_valle(c, fin)
    # regla respiro: 0,8 a 1,0 s despues del final real de la voz (2,0 s)
    assert 2.0 + 0.8 - 0.03 <= fin <= 2.0 + 1.0 + 0.03, fin


def test_el_corte_inicial_cae_en_el_valle_aunque_whisper_marque_tarde(tmp_path):
    # silencio 0-1 s, voz 1-3 s. Whisper marca el inicio en 1,2 s (0,2 s tarde)
    db = _db(tmp_path, [(1, 0), (2, .3), (1, 0)])
    c = Cortador(db, [("hola", 1.2, 2.5)], TPL.cortes, TPL.cortes.reglas["v1"])
    (ini, _), = c.calcular([(1.2, 2.5)])
    assert _en_valle(c, ini) and 0.6 < ini < 1.0, ini


def test_el_valle_no_sale_del_radio_de_mas_menos_03_s(tmp_path):
    # un unico valle (0,5 s de silencio, 1,0-1,5): los puntos a mas de 0,3 s de el no pueden saltar hasta alli
    db = _db(tmp_path, [(1, .3), (.5, 0), (1, .3)])
    c = Cortador(db, [], TPL.cortes, TPL.cortes.reglas["v1"])
    for t in (0.5, 0.65, 1.85, 2.0):
        v = c.valle(t, 0, 2.5)
        assert abs(v - t) <= TPL.cortes.radio_valle_s + 1e-6, (t, v)
    assert _en_valle(c, c.valle(0.8, 0, 2.5))  # a 0,2 s del valle: cae en el valle


def test_golpe_corto_valle_palabra_es_un_conteo_y_se_corta_en_el_valle(tmp_path):
    # silencio 1 s, golpe de 0,08 s (conteo en voz baja), valle 0,25 s, palabra de 1,7 s, silencio
    db = _db(tmp_path, [(1.0, 0), (0.08, .3), (0.25, 0), (1.7, .3), (1.5, 0)])
    c = Cortador(db, [("uno", 1.0, 1.1), ("hola", 1.33, 3.0)], TPL.cortes, TPL.cortes.reglas["v1"])
    (ini, _), = c.calcular([(1.0, 3.0)])  # Whisper marca el inicio en el golpe
    assert 1.08 <= ini <= 1.33 and _en_valle(c, ini), ini  # despues del golpe, dentro del valle


def test_un_golpe_largo_no_es_un_conteo_y_se_conserva(tmp_path):
    db = _db(tmp_path, [(1.0, 0), (0.5, .3), (0.25, 0), (1.5, .3), (1.5, 0)])
    c = Cortador(db, [("hola", 1.0, 3.0)], TPL.cortes, TPL.cortes.reglas["v1"])
    (ini, _), = c.calcular([(1.0, 3.0)])
    assert ini < 1.05  # la palabra de 0,5 s se conserva entera


# ---------- trabajos de punta a punta con un video sintetico ----------
def _video(path: Path, segmentos, dur):
    wav = path.with_suffix(".wav")
    _wav(wav, segmentos, sr=48000)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i",
                    f"testsrc=size=640x480:rate=30:duration={dur}", "-i", str(wav), "-shortest",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(path)], check=True)
    wav.unlink()


def _esperar(c: TestClient, url: str) -> dict:
    fin = time.monotonic() + 120
    while time.monotonic() < fin:
        d = c.get(url).json()
        if d["estado"] in ("listo", "error"):
            return d
        time.sleep(0.2)
    raise AssertionError("el render no termino")


def _correr(c: TestClient, **body):
    r = c.post("/render", json={"video": "v.mp4", "plantilla": "kenny", **body})
    assert r.status_code == 202, r.text
    job = r.json()
    assert len(job["job_id"]) == 32 and job["estado_url"] == "/jobs/" + job["job_id"]
    return job, _esperar(c, job["estado_url"])


def _sonda(mp4: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,codec_type:format=duration",
                          "-of", "json", str(mp4)], capture_output=True, text=True).stdout
    return json.loads(out)


def _loudness(mp4: Path) -> tuple[float, float]:
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(mp4), "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])


needs_ffmpeg = pytest.mark.skipif(not _ffmpeg_ok(), reason="FFmpeg con subtitles/loudnorm/alimiter/lut3d no disponible")
PALABRAS_E2E = [["Hola", 0.6, 0.9], ["mundo.", 1.0, 1.4]]


@needs_ffmpeg
def test_render_en_dos_llamadas_duracion_loudness_y_temporales(entorno, tmp_path):
    _video(entorno.media_dir / "v.mp4", [(4, .3)], 4)
    c = TestClient(app)
    job, d = _correr(c, receta={"nombre": "prueba", "piezas": [[0.5, 3.0]]}, palabras=PALABRAS_E2E)
    assert d["estado"] == "listo", d
    assert d["descarga"] == f"/jobs/{job['job_id']}/download" and d["info"]["piezas"] == 1
    r = c.get(d["descarga"])
    assert r.status_code == 200 and r.headers["content-type"] == "video/mp4"
    out = tmp_path / "o.mp4"
    out.write_bytes(r.content)
    p = _sonda(out)
    video = next(s for s in p["streams"] if s["codec_type"] == "video")
    assert (video["width"], video["height"]) == (1440, 1080)             # formato de la plantilla
    assert abs(float(p["format"]["duration"]) - 2.5) < 0.1                # duracion esperada: 3,0 - 0,5
    lufs, pico = _loudness(out)
    assert abs(lufs - TPL.audio.objetivo_lufs) <= 1.0, lufs               # cerca de -15 LUFS
    assert pico <= 0.0, pico                                              # pico <= 0 dB
    # en disco quedan solo el MP4 y job.json: ningun intermedio
    assert sorted(x.name for x in (entorno.work_dir / "jobs" / job["job_id"]).iterdir()) == ["job.json", "prueba.mp4"]


@needs_ffmpeg
def test_la_pausa_agrega_silencio_al_final_y_la_duracion_la_incluye(entorno, tmp_path):
    _video(entorno.media_dir / "v.mp4", [(4, .3)], 4)
    c = TestClient(app)
    _, d = _correr(c, receta={"nombre": "p", "piezas": [[0.5, 3.0]], "pausa": [[3.0, 0.6]]}, palabras=PALABRAS_E2E)
    assert d["estado"] == "listo", d
    assert abs(d["info"]["duracion_s"] - 3.1) < 0.01
    out = tmp_path / "o.mp4"
    out.write_bytes(c.get(d["descarga"]).content)
    assert abs(float(_sonda(out)["format"]["duration"]) - 3.1) < 0.15


@needs_ffmpeg
def test_sin_el_archivo_del_lut_no_falla_y_avisa(entorno):
    d0 = yaml.safe_load((entorno.templates_dir / "kenny.yaml").read_text(encoding="utf-8"))
    d0["color"]["lut"] = ["lut/no_existe_a.cube", "lut/no_existe_b.cube"]
    (entorno.templates_dir / "kenny.yaml").write_text(yaml.safe_dump(d0, allow_unicode=True), encoding="utf-8")
    _video(entorno.media_dir / "v.mp4", [(4, .3)], 4)
    c = TestClient(app)
    r = c.post("/render", json={"video": "v.mp4", "plantilla": "kenny", "palabras": PALABRAS_E2E,
                                "receta": {"piezas": [[0.5, 3.0]]}})
    assert r.status_code == 202 and "Sin LUT" in r.json()["advertencias"][0]  # el aviso llega en la misma respuesta
    d = _esperar(c, r.json()["estado_url"])
    assert d["estado"] == "listo", d
    assert any("no_existe_a.cube" in a for a in d["advertencias"])


def test_una_musica_que_no_existe_se_rechaza_al_pedir_el_render(entorno):
    (entorno.media_dir / "v.mp4").write_bytes(b"x")
    r = _post(TestClient(app), palabras=PALABRAS_E2E, receta={"piezas": [[0.5, 3.0]], "musica": "no_esta.mp3"})
    assert r.status_code == 422 and "no_esta.mp3" in r.json()["detail"]  # antes de renderizar, no a medio render


def test_una_pausa_fuera_de_los_tramos_se_rechaza(entorno):
    (entorno.media_dir / "v.mp4").write_bytes(b"x")
    r = _post(TestClient(app), receta={"piezas": [[0.5, 3.0]], "pausa": [[10.0, 0.6]]})
    assert r.status_code == 422 and "pausa" in r.json()["detail"]


@needs_ffmpeg
def test_los_temporales_se_borran_a_las_24_horas(entorno):
    _video(entorno.media_dir / "v.mp4", [(4, .3)], 4)
    c = TestClient(app)
    job, d = _correr(c, receta={"nombre": "x", "piezas": [[0.5, 1.5]]}, palabras=PALABRAS_E2E)
    assert d["estado"] == "listo"
    carpeta = entorno.work_dir / "jobs" / job["job_id"]
    assert sweep(entorno.work_dir, entorno.temp_ttl_hours, now=time.time() + 23 * 3600) == 0 and carpeta.exists()
    assert sweep(entorno.work_dir, entorno.temp_ttl_hours, now=time.time() + 25 * 3600) == 1
    assert c.get(job["estado_url"]).status_code == 404


def test_el_inicio_no_retrocede_hasta_la_muletilla_quitada(tmp_path):
    # voz continua 0-2,5 s: «Entonces» (0-0,8) pegada a «te cuento» (0,8-2,4). El tramo empieza en 0,8 s
    # (se quitó «Entonces»): el corte no puede volver a meterse dentro de la muletilla.
    db = _db(tmp_path, [(2.5, .3), (1.0, 0)])
    c = Cortador(db, [("Entonces", 0.0, 0.8), ("te", 0.8, 1.0), ("cuento", 1.0, 2.4)], TPL.cortes, TPL.cortes.reglas["v1"])
    (ini, _), = c.calcular([(0.8, 2.4)])
    assert ini >= 0.8 - 1e-6, ini


def test_un_inicio_tardio_dentro_de_la_primera_palabra_no_la_salta(tmp_path):
    # la primera palabra del tramo es larga y el tramo arranca un poco dentro de ella: no es «la anterior»
    db = _db(tmp_path, [(1, 0), (2, .3), (1, 0)])
    c = Cortador(db, [("hola", 1.0, 2.5)], TPL.cortes, TPL.cortes.reglas["v1"])
    (ini, _), = c.calcular([(1.1, 2.5)])
    assert ini <= 1.1, ini


# ---------- 0.3.41 · bloques del Editor por capas ----------
def _bloques_en_plantilla(entorno, **secciones):
    d0 = yaml.safe_load((entorno.templates_dir / "kenny.yaml").read_text(encoding="utf-8"))
    d0.update(secciones)
    (entorno.templates_dir / "kenny.yaml").write_text(yaml.safe_dump(d0, allow_unicode=True), encoding="utf-8")


ROTULOS = {"activo": True, "tamano": 40, "tamano_sub": 28, "color_texto": "#FFFFFF", "color_sub": "#F2C6D0",
           "posicion": "centro", "margen_v": 0}


def test_rotulos_y_entrada_suave_en_el_ass():
    from app.render.receta import RotuloReceta
    from app.templates.schema import Rotulos
    sub = TPL.subtitulos.model_copy(update={"animacion": "suave"})
    ass = subs.generar_ass([("Hola", 0.0, 1.0)], sub, 1080, 1920,
                           rotulos=(Rotulos(**ROTULOS), [RotuloReceta(desde=0.5, hasta=2.0, texto="7:22 am", sub="Cabello")]))
    assert "Style: Rotulo," in ass
    assert r"{\fad(120,80)}Hola" in ass
    assert r"Rotulo,,0,0,0,,{\fad(250,200)}7:22 am\N{\fs28\1c&H" in ass and "&}Cabello" in ass


def test_sin_bloques_en_la_plantilla_el_video_no_cambia():
    r = Receta(piezas=[(0.0, 3.0)], rotulos=[{"desde": 0, "hasta": 1, "texto": "x"}], filtros=[{"desde": 0, "hasta": 1, "tipo": "bn"}],
               graficos=[{"archivo": "x.png", "desde": 0, "hasta": 1}])
    sin = graph.construir_video([(0.0, 3.0)], Receta(piezas=[(0.0, 3.0)]), TPL, 3.0, [], None, None)
    con = graph.construir_video([(0.0, 3.0)], r, TPL, 3.0, [], None, None)
    assert sin == con  # kenny no activa filtros ni graficos


def test_receta_rechaza_tramos_al_reves_en_bloques():
    with pytest.raises(ValueError, match="rotulos, graficos o filtros"):
        Receta(piezas=[(0.0, 3.0)], filtros=[{"desde": 2, "hasta": 1, "tipo": "bn"}])


@needs_ffmpeg
def test_render_con_rotulos_grafico_y_filtro(entorno, tmp_path):
    _bloques_en_plantilla(entorno, rotulos=ROTULOS, graficos={"activo": True, "ancho_max": 0.5, "max_por_clip": 4},
                          filtros={"activo": True})
    png = tmp_path / "sello.png"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=red:s=200x200", "-frames:v", "1", str(png)], check=True)
    _video(entorno.media_dir / "v.mp4", [(4, .3)], 4)
    c = TestClient(app)
    _, d = _correr(c, palabras=PALABRAS_E2E, receta={
        "nombre": "bloques", "piezas": [[0.5, 3.5]],
        "rotulos": [{"desde": 0.2, "hasta": 2.5, "texto": "7:22 am", "sub": "Cabello"}],
        "graficos": [{"archivo": str(png), "desde": 0.5, "hasta": 2.5, "x": 0.5, "y": 0.5, "ancho": 0.3}],
        "filtros": [{"desde": 0.0, "hasta": 3.0, "tipo": "bn"}]})
    assert d["estado"] == "listo", d
    assert not any("no se dibujan" in a or "no se aplican" in a for a in d.get("advertencias", []))
    out = tmp_path / "o.mp4"
    out.write_bytes(c.get(d["descarga"]).content)
    def pixel(x, y):  # (r, g, b) del cuadro en 1,5 s
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", "1.5", "-i", str(out), "-frames:v", "1",
                              "-vf", f"crop=2:2:{x}:{y}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        return raw[0], raw[1], raw[2]
    r, g, b = pixel(720, 540)
    assert r > 180 and g < 80 and b < 80, (r, g, b)          # el grafico rojo esta encima, sin el filtro B/N
    r2, g2, b2 = pixel(20, 20)
    assert max(r2, g2, b2) - min(r2, g2, b2) < 20, (r2, g2, b2)  # el video de fondo quedo en blanco y negro


@needs_ffmpeg
def test_grafico_que_no_existe_falla_claro(entorno):
    _bloques_en_plantilla(entorno, graficos={"activo": True, "ancho_max": 0.5, "max_por_clip": 4})
    _video(entorno.media_dir / "v.mp4", [(4, .3)], 4)
    c = TestClient(app)
    _, d = _correr(c, palabras=PALABRAS_E2E, receta={"piezas": [[0.5, 3.0]],
                   "graficos": [{"archivo": "C:/no/existe.png", "desde": 0.5, "hasta": 2.0}]})
    assert d["estado"] == "error" and "No encontre el grafico" in json.dumps(d, ensure_ascii=False), d
