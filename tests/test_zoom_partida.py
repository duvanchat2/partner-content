"""0.3.46 · zoom de camara y pantalla partida: validaciones y FFmpeg de verdad."""
import subprocess
from pathlib import Path

import numpy as np
import pytest
from pydantic import ValidationError

from app.render import graph
from app.render.receta import Receta
from app.templates.loader import load_template

RAIZ = Path(__file__).resolve().parent.parent
TPL = load_template("demo", RAIZ / "templates")
W, H = TPL.formato.ancho, TPL.formato.alto


def _receta(**kw) -> Receta:
    return Receta(keep=[(0.0, 4.0)], **kw)


# ---------- validaciones ----------
def test_zoom_validaciones():
    assert _receta(zooms=[{"desde": 1, "hasta": 3}]).zooms[0].escala == 1.2
    malos = [
        [{"desde": 1, "hasta": 1.3}],                                  # demasiado corto para notarse
        [{"desde": 1, "hasta": 3, "escala": 1.01}],                    # casi no se nota
        [{"desde": 1, "hasta": 3, "escala": 3}],                       # demasiado cerca
        [{"desde": 1, "hasta": 3}, {"desde": 2.5, "hasta": 4}],        # se pisan
        [{"desde": 1, "hasta": 3, "otro": 1}],                         # campo que no existe
    ]
    for z in malos:
        with pytest.raises(ValidationError):
            _receta(zooms=z)
    _receta(zooms=[{"desde": 1, "hasta": 2}, {"desde": 2, "hasta": 3}])  # uno detras de otro, sin pisarse


def test_partida_validaciones():
    ok = {"paneles": [{"region": {"x1": 0.5}}, {"region": {"x0": 0.5}}]}
    assert _receta(partida=ok).partida.direccion == "vertical"
    malos = [{"paneles": [{}]}, {"paneles": [{}, {}, {}]}, {**ok, "proporcion": 0.9}, {**ok, "direccion": "diagonal"},
             {**ok, "desde": 3, "hasta": 2}, {"paneles": [{"region": {"x0": 0.95}}, {}]}]
    for m in malos:
        with pytest.raises(ValidationError):
            _receta(partida=m)


def test_sin_zoom_ni_partida_el_filtro_es_el_de_siempre():
    s = graph.construir_video([(0.0, 4.0)], _receta(), TPL, 4.0, [], None, None)
    assert "eval=frame" not in s and "vstack" not in s and "split" not in s


def test_tamanos_de_la_partida_suman_el_cuadro():
    p = {"paneles": [{}, {}], "proporcion": 0.6}
    assert graph.tamanos_partida(_receta(partida=p), TPL.formato) == [(W, 1152), (W, H - 1152)]
    h = _receta(partida={**p, "direccion": "horizontal"})
    (w1, a1), (w2, a2) = graph.tamanos_partida(h, TPL.formato)
    assert w1 + w2 == W and a1 == a2 == H and w1 % 2 == 0


# ---------- FFmpeg de verdad ----------
def _correr(tmp_path: Path, bruto: Path, receta: Receta, dur: float = 4.0) -> Path:
    script = tmp_path / "g.txt"
    script.write_text(graph.construir_video([(0.0, dur)], receta, TPL, dur, [], None, None), encoding="utf-8")
    out = tmp_path / "salida.mp4"
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(bruto), "-filter_complex_script", str(script),
                        "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "10", str(out)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr + "\n" + script.read_text(encoding="utf-8")
    return out


def _cuadro(video: Path, t: float) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", str(video), "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)


def _caja(tmp_path: Path) -> Path:
    """Fondo gris con una caja blanca de 200 x 200 en el centro."""
    v = tmp_path / "caja.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=gray:s={W}x{H}:r=10:d=4",
                    "-vf", f"drawbox=x={W // 2 - 100}:y={H // 2 - 100}:w=200:h=200:color=white:t=fill",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "5", str(v)], check=True)
    return v


def _blanco(img: np.ndarray) -> tuple[int, float]:
    """(ancho, centro x) de lo blanco."""
    cols = np.where((img.min(axis=2) > 220).any(axis=0))[0]
    return int(cols.max() - cols.min() + 1), float((cols.max() + cols.min()) / 2)


def test_zoom_se_acerca_suave_se_queda_y_vuelve(tmp_path):
    out = _correr(tmp_path, _caja(tmp_path), _receta(zooms=[{"desde": 1.0, "hasta": 3.0, "escala": 1.5, "entrada_s": 0.5,
                                                              "foco_x": 0.5, "foco_y": 0.5}]))
    forma = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(out)],
                           capture_output=True, text=True).stdout.strip()
    assert forma == f"{W},{H}"                 # el zoom no cambia el tamano del clip
    ancho = {t: _blanco(_cuadro(out, t))[0] for t in (0.3, 1.2, 2.0, 3.8)}
    assert abs(ancho[0.3] - 200) <= 6          # antes: sin zoom
    assert abs(ancho[1.2] - 235) <= 8          # a 0,2 s de empezar: curva suave (3p^2-2p^3 = 0,35 del camino), no lineal
    assert abs(ancho[2.0] - 300) <= 8          # en lo alto: 1,5 veces
    assert abs(ancho[3.8] - 200) <= 6          # despues: volvio


def test_zoom_se_acerca_hacia_el_foco(tmp_path):
    z = {"desde": 0.5, "hasta": 3.5, "escala": 1.5, "foco_x": 0.0, "foco_y": 0.5}
    out = _correr(tmp_path, _caja(tmp_path), _receta(zooms=[z]))
    ancho, centro = _blanco(_cuadro(out, 2.0))
    assert abs(ancho - 300) <= 8
    assert abs(centro - W * 0.75) <= 12   # foco a la izquierda: la caja se corre a la derecha (centro original 540 -> 810)
    assert abs(_blanco(_cuadro(out, 0.2))[1] - W / 2) <= 6


def _bruto_dos_mitades(tmp_path: Path) -> Path:
    """Izquierda roja y derecha verde (dos personas lado a lado)."""
    v = tmp_path / "mitades.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=red:s={W // 2}x{H}:r=10:d=4",
                    "-f", "lavfi", "-i", f"color=c=green:s={W // 2}x{H}:r=10:d=4", "-filter_complex", "[0:v][1:v]hstack[v]",
                    "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "5", str(v)], check=True)
    return v


def _es(px, nombre):
    r, g, b = (int(x) for x in px)
    return {"rojo": r > 180 and g < 90 and b < 90, "verde": g > 90 and r < 80 and b < 80,
            "negro": r < 40 and g < 40 and b < 40}[nombre]


def test_partida_vertical_en_su_tramo_y_el_resto_normal(tmp_path):
    partida = {"paneles": [{"region": {"x1": 0.5}}, {"region": {"x0": 0.5}}], "desde": 1.0, "hasta": 3.0}
    out = _correr(tmp_path, _bruto_dos_mitades(tmp_path), _receta(partida=partida))
    antes, durante, despues = _cuadro(out, 0.3), _cuadro(out, 2.0), _cuadro(out, 3.6)
    for normal in (antes, despues):  # lado a lado como el original
        assert _es(normal[H // 2, W // 4], "rojo") and _es(normal[H // 2, 3 * W // 4], "verde")
    # partida: el panel de arriba es lo rojo (a todo el ancho) y el de abajo lo verde
    assert all(_es(durante[H // 4, x], "rojo") for x in (10, W // 2, W - 10))
    assert all(_es(durante[3 * H // 4, x], "verde") for x in (10, W // 2, W - 10))
    assert _es(durante[H // 2, W // 2], "negro")  # la linea que separa


def test_partida_horizontal_sin_separador_y_con_zoom_a_la_vez(tmp_path):
    partida = {"paneles": [{"region": {"x1": 0.5}}, {"region": {"x0": 0.5}}], "direccion": "horizontal",
               "separador": False, "proporcion": 0.5}
    out = _correr(tmp_path, _bruto_dos_mitades(tmp_path),
                  _receta(partida=partida, zooms=[{"desde": 0.5, "hasta": 2.0, "escala": 1.3}]))
    f = _cuadro(out, 3.0)
    assert _es(f[H // 2, W // 4], "rojo") and _es(f[H // 2, 3 * W // 4], "verde")
    assert not _es(f[H // 2, W // 2 - 8], "negro") and not _es(f[H // 2, W // 2 + 8], "negro")  # sin linea


def test_partida_con_region_tambien_en_la_imagen_de_base(tmp_path):
    """La imagen de siempre (con `region`) y la partida conviven: el grafo se arma y corre."""
    partida = {"paneles": [{}, {}], "desde": 0, "hasta": 1}
    out = _correr(tmp_path, _bruto_dos_mitades(tmp_path), _receta(region={"x0": 0.5}, partida=partida))
    assert _es(_cuadro(out, 2.0)[H // 2, W // 2], "verde")  # despues de la partida: la zona de la derecha (verde) llena el cuadro


def test_describir_dice_la_verdad_sobre_zoom_y_pantalla_partida(tmp_path):
    from app.templates import describir
    base = describir.describir(RAIZ / "templates" / "demo.yaml")
    assert {"zoom", "pantalla partida", "marco REC"} <= set(base["no_tiene"])
    rec = {"keep": [[0, 5]], "zooms": [{"desde": 1, "hasta": 3}], "partida": {"paneles": [{}, {}]}}
    d = describir.describir(RAIZ / "templates" / "demo.yaml", rec)
    assert "1 zoom de camara" in d["texto"] and "pantalla partida" in d["texto"]
    assert "zoom" not in d["no_tiene"] and "pantalla partida" not in d["no_tiene"]
    assert "cortes al ritmo de la musica" in d["no_tiene"]  # eso sigue sin existir


def test_render_completo_avisa_si_el_zoom_o_un_panel_agrandan_mucho(tmp_path, monkeypatch):
    from app import cli
    from app.render.service import Renderer
    monkeypatch.delenv("TEMPLATES_DIR", raising=False)
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    v = tmp_path / "v.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=blue:s=720x1280:r=30:d=6",
                    "-f", "lavfi", "-i", "sine=f=220:d=6", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", str(v)], check=True)
    palabras = [{"word": w, "start": s, "end": e} for w, s, e in [("Esto", 0.3, 0.5), ("es", 0.5, 0.6), ("importante", 0.7, 1.2)]]
    receta = Receta(piezas=[[0, 6]], zooms=[{"desde": 1, "hasta": 3, "escala": 1.6}, {"desde": 9, "hasta": 11}],
                    partida={"paneles": [{"region": {"x1": 0.5, "y1": 0.5}}, {}], "desde": 10})
    res = Renderer(cli.ajustes(), None).render(v, receta, RAIZ / "templates" / "demo.yaml", palabras, job=tmp_path / "j")
    texto = " ".join(res.advertencias)
    assert "con el zoom" in texto.lower() and "panel 1" in texto           # agranda: avisa
    assert "sin zoom, la imagen ya se agranda 1.5 veces" in texto.lower()   # y explica de donde sale (el original es mas chico)
    assert "zoom que empieza en el segundo 9" in texto                      # un zoom fuera del clip no se aplica
    assert "pantalla partida empieza en el segundo 10" in texto            # ni una partida fuera del clip
    assert res.mp4.exists()
    # un panel que ya esta en «centrar» no se manda a «centrar»
    receta2 = Receta(piezas=[[0, 6]], partida={"paneles": [{"region": {"x1": 0.5, "y1": 0.5, "ajuste": "centrar"}}, {}]})
    res2 = Renderer(cli.ajustes(), None).render(v, receta2, RAIZ / "templates" / "demo.yaml", palabras, job=tmp_path / "j2")
    t2 = " ".join(res2.advertencias)
    assert "panel 1" in t2 and "Elige una zona mas grande." in t2 and "ajuste «centrar»" not in t2.split("panel 1")[1].split("panel 2")[0]


def test_los_subtitulos_no_se_acercan_con_el_zoom(tmp_path, monkeypatch):
    """Prueba de la 0.3.46 que quedo sin hacer: el zoom acerca la imagen, no el texto."""
    from app import cli
    from app.render.service import Renderer
    monkeypatch.delenv("TEMPLATES_DIR", raising=False)
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    v = tmp_path / "v.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r=30:d=6",
                    "-f", "lavfi", "-i", "sine=f=220:d=6", "-shortest", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", str(v)], check=True)
    palabras = [{"word": w, "start": 0.5 + i * 0.4, "end": 0.9 + i * 0.4} for i, w in
                enumerate("Esto es lo importante de todo hoy".split())]
    cajas = []
    for nombre, zooms in (("sin", []), ("con", [{"desde": 0.5, "hasta": 5.5, "escala": 1.6, "entrada_s": 0.5}])):
        receta = Receta(piezas=[[0, 6]], zooms=zooms)
        res = Renderer(cli.ajustes(), None).render(v, receta, RAIZ / "templates" / "demo.yaml", palabras, job=tmp_path / nombre)
        f = _cuadro(res.mp4, 2.0)   # en lo alto del zoom, con un subtitulo en pantalla
        ys, xs = np.nonzero(f.min(axis=2) > 200)
        assert len(xs) > 200, "no se ve el subtitulo"
        cajas.append((xs.min(), xs.max(), ys.min(), ys.max()))
    assert all(abs(a - b) <= 6 for a, b in zip(*cajas)), cajas   # mismo lugar y mismo tamano con y sin zoom
