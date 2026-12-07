"""CLI (python -m app.cli): transcribir, editar y vista-previa con un video sintetico, sin servidor."""
import json
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

from app import cli
from app.transcribe.service import Transcriber

RAIZ = Path(__file__).resolve().parent.parent


def _ffmpeg_ok() -> bool:
    if not shutil.which("ffmpeg"):
        return False
    f = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout
    return all(x in f for x in (" subtitles ", " loudnorm ", " alimiter "))


pytestmark = pytest.mark.skipif(not _ffmpeg_ok(), reason="requiere FFmpeg con subtitles/loudnorm/alimiter")


def _video(path: Path, dur: float = 4, size: str = "640x480"):
    """El mismo video sintetico de tests/test_render.py: testsrc con un tono continuo."""
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i",
                    f"testsrc=size={size}:rate=30:duration={dur}", "-f", "lavfi", "-i", f"sine=f=220:d={dur}",
                    "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(path)], check=True)
    return path


def _sonda(mp4: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,codec_type:format=duration",
                          "-of", "json", str(mp4)], capture_output=True, text=True).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    return {"ancho": v["width"], "alto": v["height"], "dur": float(d["format"]["duration"])}


@pytest.fixture
def entorno(tmp_path, monkeypatch):
    """Plantillas con kenny sin LUT (los .cube no estan en todas las copias) y WORK_DIR temporal."""
    tdir = tmp_path / "templates"
    (tdir / "musica").mkdir(parents=True)
    d = yaml.safe_load((RAIZ / "templates" / "kenny.yaml").read_text(encoding="utf-8"))
    d["color"]["lut"] = []
    (tdir / "kenny.yaml").write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    monkeypatch.setenv("TEMPLATES_DIR", str(tdir))
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    return tmp_path


PALABRAS = [{"word": "Hola", "start": 0.6, "end": 0.9}, {"word": "mundo.", "start": 1.0, "end": 1.4}]


def _transcripcion(tmp: Path) -> Path:
    p = tmp / "t.json"
    p.write_text(json.dumps({"words": PALABRAS}), encoding="utf-8")
    return p


def _receta(tmp: Path, datos) -> Path:
    p = tmp / "r.json"
    p.write_text(json.dumps(datos), encoding="utf-8")
    return p


# ---------- transcribir ----------
class FakeModel:
    def transcribe(self, audio, **kw):
        ws = [SimpleNamespace(word=f" {w['word']} ", start=w["start"], end=w["end"]) for w in PALABRAS]
        return [SimpleNamespace(words=ws)], SimpleNamespace(language="es", duration=4.0)


def test_transcribir_escribe_palabras_con_tiempos_y_texto_pegable(entorno, monkeypatch, capsys):
    def fake(s):
        t = Transcriber(s)
        t._model = FakeModel()  # el audio se extrae de verdad; solo el modelo es falso
        return t
    monkeypatch.setattr(cli, "_transcriber", fake)
    v = _video(entorno / "v.mp4")
    out, txt = entorno / "t.json", entorno / "t.txt"
    assert cli.main(["transcribir", "--video", str(v), "--salida", str(out), "--texto", str(txt)]) == 0
    d = json.loads(out.read_text(encoding="utf-8"))
    assert d["words"] == PALABRAS and d["duration_s"] == 4.0
    assert d["texto"] == "[00:00.6-00:01.4] Hola mundo." == txt.read_text(encoding="utf-8").strip()
    assert "2 palabras" in capsys.readouterr().out


def test_transcribir_video_inexistente_sale_con_1_y_mensaje(entorno, capsys):
    assert cli.main(["transcribir", "--video", str(entorno / "no.mp4"), "--salida", str(entorno / "t.json")]) == 1
    assert "Video no encontrado" in capsys.readouterr().err


# ---------- editar ----------
def test_editar_una_receta_da_el_mp4_con_el_formato_y_la_duracion(entorno, capsys):
    v = _video(entorno / "v.mp4")
    r = _receta(entorno, {"nombre": "prueba", "piezas": [[0.5, 3.0]]})
    out = entorno / "salida" / "clip.mp4"
    code = cli.main(["editar", "--video", str(v), "--receta", str(r), "--plantilla", "kenny",
                     "--salida", str(out), "--transcripcion", str(_transcripcion(entorno))])
    texto = capsys.readouterr().out
    assert code == 0, texto
    p = _sonda(out)
    assert (p["ancho"], p["alto"]) == (1440, 1080) and abs(p["dur"] - 2.5) < 0.1
    assert "[OK ] clip" in texto and "Editado clip" in texto
    assert list((entorno / "work").iterdir()) == []  # la carpeta de trabajo queda limpia


def test_editar_valida_antes_y_no_renderiza_una_receta_mala(entorno, capsys):
    v = _video(entorno / "v.mp4")
    r = _receta(entorno, {"piezas": [[0.5, 3.0]], "grade": "eq=1"})
    out = entorno / "clip.mp4"
    assert cli.main(["editar", "--video", str(v), "--receta", str(r), "--plantilla", "kenny", "--salida", str(out)]) == 1
    texto = capsys.readouterr().out
    assert "[MAL]" in texto and "grade: campo no soportado" in texto
    assert not out.exists()


def test_editar_regla_inexistente_en_la_plantilla_se_rechaza_al_validar(entorno, capsys):
    v = _video(entorno / "v.mp4")
    r = _receta(entorno, {"piezas": [[0.5, 3.0]], "reglas": "inventada"})
    assert cli.main(["editar", "--video", str(v), "--receta", str(r), "--plantilla", "kenny",
                     "--salida", str(entorno / "c.mp4")]) == 1
    assert "inventada" in capsys.readouterr().out


def test_editar_varias_recetas_por_clave(entorno, capsys):
    v = _video(entorno / "v.mp4")
    r = _receta(entorno, {"C1": {"piezas": [[0.2, 1.4]]}, "C2": {"piezas": [[2.0, 3.6]]}})
    base = ["editar", "--video", str(v), "--receta", str(r), "--plantilla", "kenny",
            "--transcripcion", str(_transcripcion(entorno))]
    # con varias y un .mp4 de salida hay que elegir
    assert cli.main(base + ["--salida", str(entorno / "x.mp4")]) == 1
    assert "--clave" in capsys.readouterr().err
    # --clave edita solo esa
    assert cli.main(base + ["--salida", str(entorno / "c2.mp4"), "--clave", "C2"]) == 0
    assert abs(_sonda(entorno / "c2.mp4")["dur"] - 1.6) < 0.1
    # una carpeta de salida edita todas
    assert cli.main(base + ["--salida", str(entorno / "todos")]) == 0
    assert sorted(x.name for x in (entorno / "todos").iterdir()) == ["C1.mp4", "C2.mp4"]
    assert cli.main(base + ["--salida", str(entorno / "y.mp4"), "--clave", "C9"]) == 1


def test_editar_receta_que_no_es_json(entorno, capsys):
    v = _video(entorno / "v.mp4")
    r = entorno / "r.json"
    r.write_text("{no es json", encoding="utf-8")
    assert cli.main(["editar", "--video", str(v), "--receta", str(r), "--plantilla", "kenny",
                     "--salida", str(entorno / "c.mp4")]) == 1
    assert "no es un JSON valido" in capsys.readouterr().err


def test_editar_con_la_plantilla_demo_da_un_vertical_a_menos_15_lufs(tmp_path, monkeypatch, capsys):
    """La plantilla real de templates/ (no una copia): 1080x1920, sin LUT, con subtitulos y sin avisos."""
    monkeypatch.delenv("TEMPLATES_DIR", raising=False)
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    v = _video(tmp_path / "v.mp4", size="1920x1080")  # horizontal, como sale de una camara
    r = _receta(tmp_path, {"nombre": "demo", "keep": [[0.6, 1.4]], "piezas": [[0.5, 3.0]], "cx": 0.5})
    out = tmp_path / "demo.mp4"
    code = cli.main(["editar", "--video", str(v), "--receta", str(r), "--plantilla", "demo",
                     "--salida", str(out), "--transcripcion", str(_transcripcion(tmp_path))])
    texto = capsys.readouterr().out
    assert code == 0, texto
    p = _sonda(out)
    assert (p["ancho"], p["alto"]) == (1080, 1920) and abs(p["dur"] - 2.5) < 0.1
    assert "Sin LUT" not in texto  # sin LUT a proposito: no hay advertencia de LUT faltante
    lufs = float(texto.split(" LUFS")[0].rsplit(" ", 1)[-1])
    assert abs(lufs - -15) <= 1.0


def test_los_subtitulos_de_demo_usan_la_fuente_de_la_plantilla_y_no_otra(tmp_path):
    """libass reemplaza en silencio una fuente que no encuentra (por Arial en Windows): se mira su eleccion."""
    from app.render import subs
    from app.templates.loader import load_template
    tpl = load_template("demo", RAIZ / "templates")
    ass = tmp_path / "s.ass"
    ass.write_text(subs.generar_ass([("Hola", 0, 1)], tpl.subtitulos, 1080, 1920), encoding="utf-8")
    fuentes = str(RAIZ / "templates" / tpl.subtitulos.carpeta_fuentes).replace("\\", "/").replace(":", "\\:")
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "debug", "-y", "-f", "lavfi", "-i", "color=s=1080x1920:d=1",
                        "-vf", f"subtitles=s.ass:fontsdir='{fuentes}'", "-frames:v", "1", "f.png"],
                       capture_output=True, text=True, cwd=tmp_path)
    eleccion = [ln for ln in r.stderr.splitlines() if "fontselect:" in ln]
    assert eleccion and all("-> TeXGyreHeros" in ln for ln in eleccion), eleccion


# ---------- vista previa ----------
def test_vista_previa_baja_a_720_de_ancho_y_mantiene_la_proporcion(entorno):
    v = _video(entorno / "v.mp4", dur=3, size="1080x1920")
    out = entorno / "prev.mp4"
    assert cli.main(["vista-previa", "--video", str(v), "--salida", str(out)]) == 0
    p = _sonda(out)
    assert (p["ancho"], p["alto"]) == (720, 1280) and abs(p["dur"] - 3) < 0.15
    assert out.stat().st_size <= 20 * 1024 * 1024


def test_vista_previa_respeta_el_peso_maximo(entorno):
    v = _video(entorno / "v.mp4", dur=6, size="1080x1920")
    out = entorno / "prev.mp4"
    assert cli.main(["vista-previa", "--video", str(v), "--salida", str(out), "--max-mb", "0.4"]) == 0
    assert out.stat().st_size <= 0.4 * 1024 * 1024


def test_vista_previa_no_agranda_un_video_chico(entorno):
    v = _video(entorno / "v.mp4", dur=2, size="320x240")
    out = entorno / "prev.mp4"
    assert cli.main(["vista-previa", "--video", str(v), "--salida", str(out)]) == 0
    p = _sonda(out)
    assert (p["ancho"], p["alto"]) == (320, 240)


def test_vista_previa_que_no_cabe_en_el_peso_falla_y_no_deja_archivo(entorno, capsys):
    v = _video(entorno / "v.mp4", dur=6, size="320x240")
    out = entorno / "prev.mp4"
    assert cli.main(["vista-previa", "--video", str(v), "--salida", str(out), "--max-mb", "0.01"]) == 1
    assert "no cabe" in capsys.readouterr().err and not out.exists()


def test_se_corre_como_modulo():
    r = subprocess.run([sys.executable, "-m", "app.cli", "--help"], capture_output=True, text=True, cwd=RAIZ)
    assert r.returncode == 0 and all(c in r.stdout for c in ("transcribir", "editar", "vista-previa"))


def test_cargar_env_local_no_pisa_y_limpia_cache(tmp_path, monkeypatch):
    from app import cli
    f = tmp_path / "creator-os.env"
    f.write_text("# comentario\nTRANSCRIBER=assemblyai\nWHISPER_MODEL='base'\nYA_DEFINIDA=nuevo\nlinea sin igual\n", encoding="utf-8")
    monkeypatch.delenv("TRANSCRIBER", raising=False)
    monkeypatch.delenv("WHISPER_MODEL", raising=False)
    monkeypatch.setenv("YA_DEFINIDA", "viejo")
    cargadas = cli.cargar_env_local(f)
    assert set(cargadas) == {"TRANSCRIBER", "WHISPER_MODEL"}
    import os
    assert os.environ["TRANSCRIBER"] == "assemblyai" and os.environ["WHISPER_MODEL"] == "base"
    assert os.environ["YA_DEFINIDA"] == "viejo"
    assert cli.get_settings().transcriber == "assemblyai"
    os.environ.pop("TRANSCRIBER", None)
    os.environ.pop("WHISPER_MODEL", None)
    cli.get_settings.cache_clear()


def test_cargar_env_local_sin_archivo(tmp_path):
    from app import cli
    assert cli.cargar_env_local(tmp_path / "no-existe.env") == []


def test_se_puede_llamar_por_ruta_desde_otra_carpeta(tmp_path):
    """La ronda llama «<python> <motor>/app/cli.py --trabajo …» sin cd ni PYTHONPATH (otro comando pediría permiso)."""
    cli = Path(__file__).resolve().parent.parent / "app" / "cli.py"
    r = subprocess.run([sys.executable, str(cli), "--trabajo", str(tmp_path / "tmp"), "transcribir", "--help"],
                       cwd=tmp_path, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert "--video" in r.stdout

# ---------- huella ----------
def test_huella_lee_por_bloques_sin_configuracion(tmp_path, monkeypatch, capsys):
    import hashlib
    import io

    datos = b"video sintetico\x00" * 150000
    video = tmp_path / "clip.mp4"
    video.write_bytes(datos)
    lecturas = []

    class LecturaAcotada(io.BytesIO):
        def read(self, n=-1):
            assert 0 < n <= 1024 * 1024, "No debe cargar el video entero"
            lecturas.append(n)
            return super().read(n)

    abrir = Path.open

    def abrir_video(p, *args, **kwargs):
        return LecturaAcotada(datos) if p == video else abrir(p, *args, **kwargs)

    def no_configuracion(*args, **kwargs):
        pytest.fail("huella no necesita leer configuracion ni claves")

    monkeypatch.setattr(Path, "open", abrir_video)
    monkeypatch.setattr(cli, "cargar_env_local", no_configuracion)
    monkeypatch.setattr(cli, "ajustes", no_configuracion)
    assert cli.main(["huella", "--video", str(video)]) == 0
    assert capsys.readouterr().out.strip() == hashlib.sha256(datos).hexdigest()
    assert len(lecturas) >= 3


def test_huella_contenido_igual_con_otro_nombre_y_cambio_detectado(tmp_path, capsys):
    import hashlib

    video = tmp_path / "original.mp4"
    video.write_bytes(b"contenido sintetico")
    assert cli.main(["huella", "--video", str(video)]) == 0
    huella = capsys.readouterr().out.strip()
    renombrado = video.rename(tmp_path / "renombrado.mp4")
    assert cli.main(["huella", "--video", str(renombrado)]) == 0
    assert capsys.readouterr().out.strip() == huella
    renombrado.write_bytes(b"contenido modificado")
    assert cli.main(["huella", "--video", str(renombrado)]) == 0
    nueva = capsys.readouterr().out.strip()
    assert nueva != huella
    assert nueva == hashlib.sha256(b"contenido modificado").hexdigest()


def test_huella_archivo_inexistente_o_carpeta(tmp_path, capsys):
    for video in (tmp_path / "no-existe.mp4", tmp_path):
        assert cli.main(["huella", "--video", str(video)]) == 1
        salida = capsys.readouterr()
        assert not salida.out and "Video no encontrado" in salida.err


def test_huella_error_de_lectura_no_imprime_huella(tmp_path, monkeypatch, capsys):
    video = tmp_path / "sin-permiso.mp4"
    video.write_bytes(b"sintetico")

    def denegado(*args, **kwargs):
        raise PermissionError("lectura denegada simulada")

    monkeypatch.setattr(Path, "open", denegado)
    assert cli.main(["huella", "--video", str(video)]) == 1
    salida = capsys.readouterr()
    assert not salida.out and "No se pudo leer el video" in salida.err
