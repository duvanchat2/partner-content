"""0.3.46 · marco de camara REC y texto que se escribe solo (gancho y rotulos). Se dibujan con libass de verdad."""
import re
import subprocess
from pathlib import Path

import numpy as np
import pytest

from app.render import subs
from app.render.receta import MarcoReceta, Receta, RotuloReceta
from app.templates.loader import load_template
from app.templates.schema import Rotulos

RAIZ = Path(__file__).resolve().parent.parent
TPL = load_template("demo", RAIZ / "templates")
G = TPL.gancho.model_copy(update={"activo": True, "color_acento": "#FF0000"})
ROT = Rotulos(activo=True, tamano=70, tamano_sub=40, color_texto="#FFFFFF", color_sub="#FFFFFF",
              posicion="centro", margen_v=300)
W, H = 1080, 1920


def _fotograma(tmp_path: Path, ass: str, t: float) -> np.ndarray:
    """El fotograma del segundo `t` de un fondo negro con el ASS encima, como arreglo (alto, ancho, 3)."""
    (tmp_path / "s.ass").write_text(ass, encoding="utf-8")
    fuentes = str(RAIZ / "templates" / TPL.subtitulos.carpeta_fuentes).replace("\\", "/").replace(":", "\\:")
    r = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r=25:d=8",
         "-vf", f"subtitles=s.ass:fontsdir='{fuentes}'", "-ss", f"{t}", "-frames:v", "1",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr.decode()[-500:]
    return np.frombuffer(r.stdout, np.uint8).reshape(H, W, 3)


def _luz(f: np.ndarray) -> int:
    """Cuantos pixeles tienen algo de brillo (el texto y su borde)."""
    return int((f.max(axis=2) > 40).sum())


def _rojos(f: np.ndarray) -> int:
    return int(((f[..., 0] > 200) & (f[..., 1] < 90) & (f[..., 2] < 90)).sum())


# ---------- texto que se escribe solo ----------
def test_maquina_conserva_el_formato_y_enciende_cada_letra():
    t = subs.maquina_ass(r"{\c&H0000FF&}HOLA{\r} MUN\NDO", 3.0, 0x80)
    assert r"{\c&H0000FF&}" in t and r"{\r}" in t and r"\N" in t  # el formato y el salto no se tocan
    assert t.count(r"\1a&HFF&") == 9  # una por letra visible (HOLA + MUN + DO, sin el espacio)
    ms = [int(m) for m in re.findall(r"\\t\((\d+),", t)]
    assert ms == sorted(ms) and ms[0] == 0 and ms[-1] <= 1800  # en orden y terminan antes del tope
    assert r"\4a&H80&" in t  # la sombra vuelve a su transparencia de siempre, no a opaca


def test_maquina_no_dura_mas_que_el_texto_en_pantalla():
    t = subs.maquina_ass("UNA FRASE LARGA QUE SE ESCRIBE", 0.8)  # 0,8 s en pantalla: se escribe en menos de 0,48 s
    ms = [int(m) for m in re.findall(r"\\t\((\d+),", t)]
    assert ms[-1] <= 0.6 * 800 + 1
    assert subs.maquina_ass("   ", 2.0) == "   "  # sin letras no hay nada que animar


def test_rotulo_se_escribe_letra_por_letra_y_termina_igual_que_sin_efecto(tmp_path):
    base = [RotuloReceta(desde=1, hasta=6, texto="ESTO SE ESCRIBE", sub="y sigue")]
    con = [RotuloReceta(desde=1, hasta=6, texto="ESTO SE ESCRIBE", sub="y sigue", escribir=True)]
    sin_efecto = subs.generar_ass([], TPL.subtitulos, W, H, None, None, (ROT, base))
    efecto = subs.generar_ass([], TPL.subtitulos, W, H, None, None, (ROT, con))
    final_sin = _luz(_fotograma(tmp_path, sin_efecto, 4.0))
    assert final_sin > 500
    antes = _luz(_fotograma(tmp_path, efecto, 1.05))   # recien empieza
    medio = _luz(_fotograma(tmp_path, efecto, 1.45))   # a la mitad
    final = _luz(_fotograma(tmp_path, efecto, 4.0))    # ya escrito
    assert antes < medio < final
    assert abs(final - final_sin) <= 0.01 * final_sin   # al terminar se ve igual que sin el efecto


def test_gancho_se_escribe_y_el_acento_sigue_en_su_color(tmp_path):
    texto_g, _ = subs.texto_ass_gancho(["NADIE", "TE", "DICE", "ESTO"], 3, G, TPL.subtitulos, W)
    efecto = subs.generar_ass([], TPL.subtitulos, W, H, None, (G, texto_g, 4.0), None, True)
    a = _fotograma(tmp_path, efecto, 0.1)
    z = _fotograma(tmp_path, efecto, 3.0)
    assert _luz(a) < _luz(z) * 0.4
    assert _rojos(z) > 200  # la palabra de acento sigue saliendo en rojo al terminar
    ref = subs.generar_ass([], TPL.subtitulos, W, H, None, (G, texto_g, 4.0), None, False)
    assert abs(_luz(z) - _luz(_fotograma(tmp_path, ref, 3.0))) <= 0.01 * _luz(z)


# ---------- marco REC ----------
def test_marco_parpadea_y_se_queda_en_la_zona_segura(tmp_path):
    ass = subs.generar_ass([], TPL.subtitulos, W, H, None, None, None, False, (MarcoReceta(), 6.0))
    encendido, apagado, otra_vez = (_fotograma(tmp_path, ass, t) for t in (0.2, 0.8, 1.2))
    assert _rojos(encendido) > 300 and _rojos(otra_vez) > 300 and _rojos(apagado) == 0  # el punto parpadea
    for f in (encendido, apagado):
        assert _luz(f) > 1500  # las esquinas y la palabra siempre estan
        ys, xs = np.nonzero(f.max(axis=2) > 40)
        assert xs.min() >= round(W * 0.05) - 4 and xs.max() <= round(W * 0.88) + 4  # no toca la columna de botones
        assert ys.min() >= round(H * 0.13) and ys.max() <= round(H * 0.69) + 4      # ni la barra de arriba ni la descripcion


def test_marco_respeta_desde_hasta_y_color(tmp_path):
    m = MarcoReceta(desde=1.0, hasta=3.0, color="#00FF00", texto="GRABANDO")
    ass = subs.generar_ass([], TPL.subtitulos, W, H, None, None, None, False, (m, 6.0))
    assert _luz(_fotograma(tmp_path, ass, 0.5)) == 0   # todavia no
    dentro = _fotograma(tmp_path, ass, 1.2)
    assert _luz(dentro) > 1500 and _rojos(dentro) == 0  # el punto es verde, no rojo
    assert ((dentro[..., 1] > 200) & (dentro[..., 0] < 90)).sum() > 300
    assert _luz(_fotograma(tmp_path, ass, 4.0)) == 0   # ya terminó


def test_marco_el_texto_es_dato_no_formato():
    m = MarcoReceta(texto=r"{\fs500}X")
    ass = subs.generar_ass([], TPL.subtitulos, W, H, None, None, None, False, (m, 4.0))
    assert r"{\fs500}" not in ass


def test_receta_valida_el_marco():
    assert Receta(keep=[(0, 5)], marco={}).marco.texto == "REC"
    for malo in ({"color": "rojo"}, {"desde": 3, "hasta": 2}, {"tipo": "otro"}, {"extra": 1}, {"texto": ""}):
        with pytest.raises(ValueError):
            Receta(keep=[(0, 5)], marco=malo)
    assert Receta(keep=[(0, 5)], gancho={"texto": "hola", "escribir": True}).gancho.escribir


# ---------- de punta a punta: pantalla dividida + marco + texto que se escribe ----------
def test_render_completo_pantalla_dividida_con_marco_y_texto(tmp_path, monkeypatch):
    import shutil

    import yaml

    from app import cli
    from app.render.service import Renderer
    if not shutil.which("ffmpeg"):
        pytest.skip("requiere FFmpeg")
    monkeypatch.delenv("TEMPLATES_DIR", raising=False)
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    v = tmp_path / "v.mp4"  # arriba un «documento» rojo, abajo la persona (verde)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y",
                    "-f", "lavfi", "-i", "color=c=red:s=720x640:r=30:d=6",
                    "-f", "lavfi", "-i", "color=c=green:s=720x640:r=30:d=6",
                    "-f", "lavfi", "-i", "sine=f=220:d=6",
                    "-filter_complex", "[0:v][1:v]vstack[v]", "-map", "[v]", "-map", "2:a", "-shortest",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(v)], check=True)
    d = yaml.safe_load((RAIZ / "templates" / "demo.yaml").read_text(encoding="utf-8"))
    d["gancho"].update(activo=True, color_acento="#FFFF00")
    plantilla = tmp_path / "p.yaml"
    plantilla.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    palabras = [{"word": w, "start": s, "end": e} for w, s, e in
                [("Esto", 0.3, 0.5), ("es", 0.5, 0.6), ("importante", 0.7, 1.2), ("hoy.", 1.2, 1.5), ("Después", 4.0, 4.4)]]
    receta = Receta(piezas=[[0, 6]], region={"x0": 0, "y0": 0.5, "x1": 1, "y1": 1},
                    marco={"color": "#0000FF"}, gancho={"texto": "Nadie te cuenta esto", "escribir": True})
    res = Renderer(cli.ajustes(), None).render(v, receta, plantilla, palabras, job=tmp_path / "j")
    ass = (tmp_path / "j" / "subs.ass").read_text(encoding="utf-8")
    assert "Style: Marco" in ass and r"\t(" in ass
    assert any("agranda" in a or "ampli" in a for a in res.advertencias)  # 720x640 llenando un cuadro vertical: aviso

    def px(t):
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", str(res.mp4), "-frames:v", "1",
                              "-vf", "scale=270:480", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True, check=True).stdout
        return np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(int)

    azul = lambda p: int(((p[:, 2] > 180) & (p[:, 0] < 80) & (p[:, 1] < 80)).sum())  # noqa: E731
    rojo = lambda p: int(((p[:, 0] > 180) & (p[:, 1] < 80) & (p[:, 2] < 80)).sum())  # noqa: E731
    for t in (0.2, 0.8, 1.2, 3.0, 5.0):
        assert rojo(px(t)) == 0, f"se ve el documento (rojo) en el segundo {t}"  # la zona de arriba nunca sale
    assert azul(px(0.2)) > 5 and azul(px(0.8)) == 0 and azul(px(1.2)) > 5  # el punto del marco parpadea


# ---------- ajustes tras la ronda 3 de pruebas (0.3.51) ----------
def test_el_texto_rec_se_pasa_abajo_si_el_gancho_va_arriba_o_se_pide(tmp_path):
    def ys(f):  # filas de lo que brilla en el cuarto de la izquierda
        r = np.nonzero(f[:, : W // 4].max(axis=2) > 40)[0]
        return r.min(), r.max()
    alto_gancho = G.model_copy(update={"posicion": "arriba"})
    asses = {
        "arriba": subs.generar_ass([], TPL.subtitulos, W, H, None, None, None, False, (MarcoReceta(), 6.0)),
        "pedido": subs.generar_ass([], TPL.subtitulos, W, H, None, None, None, False, (MarcoReceta(etiqueta="abajo"), 6.0)),
        "auto": subs.generar_ass([], TPL.subtitulos, W, H, None, (alto_gancho, "HOLA", 0.1), None, False, (MarcoReceta(), 6.0)),
    }
    f_arriba = _fotograma(tmp_path, asses["arriba"], 0.2)
    punto_arriba = np.nonzero(((f_arriba[..., 0] > 200) & (f_arriba[..., 1] < 90))[:, : W // 4].any(axis=1))[0]
    assert punto_arriba.max() < H * 0.3                                  # arriba a la izquierda
    for nombre in ("pedido", "auto"):
        f = _fotograma(tmp_path, asses[nombre], 0.5)                     # con el gancho ya apagado (dura 0,1 s)
        punto = np.nonzero(((f[..., 0] > 200) & (f[..., 1] < 90))[:, : W // 4].any(axis=1))[0]
        assert punto.min() > H * 0.5, nombre                              # abajo a la izquierda, dentro de la zona segura
        assert punto.max() <= round(H * 0.69), nombre


def test_describir_ve_el_marco_aunque_la_receta_lo_traiga_vacio():
    from app.templates import describir
    rec = {"keep": [[0, 5]], "marco": {}, "partida": {"paneles": [{}, {}]}}
    d = describir.describir(RAIZ / "templates" / "demo.yaml", rec)
    assert "Marco de camara REC" in d["texto"] and "marco REC" not in d["no_tiene"]
    assert "pantalla partida" not in d["no_tiene"]


def test_fotogramas_avisa_si_se_mira_muy_de_vez_en_cuando(tmp_path, capsys):
    from app import cli
    clip = tmp_path / "c.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=320x568:d=20:r=10",
                    "-pix_fmt", "yuv420p", str(clip)], check=True)
    assert cli.main(["fotogramas", "--video", str(clip), "--salida", str(tmp_path / "a"), "--cada", "10"]) == 0
    cap = capsys.readouterr()
    assert "aviso:" in cap.err and "--cada 1" in cap.err and '"aviso"' in cap.out
    assert cli.main(["fotogramas", "--video", str(clip), "--salida", str(tmp_path / "b"), "--cada", "1"]) == 0
    assert "aviso:" not in capsys.readouterr().err
