"""M1 · Cambios manuales del Estudio de video (`editar --cambios`): tiempos del clip -> tiempos del original."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

from app import cli
from app.render import cambios, subs
from app.render.receta import Receta
from app.render.service import asignar_pausas
from app.templates.loader import load_template

RAIZ = Path(__file__).resolve().parent.parent
TPL = load_template("kenny", RAIZ / "templates")


def _dur(pieces, pausas):
    return sum(q - p for p, q in pieces) + sum(pausas.values())


def _aplicar(lista, pieces, pausas=None, words=(), receta=None):
    receta = receta or Receta(piezas=pieces)
    return cambios.aplicar(cambios.leer(lista), receta, pieces, pausas or {}, list(words), TPL.subtitulos)


# ---------- leer ----------
def test_lee_la_lista_o_el_pedido_completo_e_ignora_campos_extra():
    lista = [{"tipo": "quitar", "desde": 1, "hasta": 2, "id": "x"}, {"tipo": "nota", "en": 3, "texto": "mas rapido"}]
    assert [c.tipo for c in cambios.leer(lista)] == ["quitar", "nota"]
    assert len(cambios.leer({"agente": "editor", "cambios": lista})) == 2


@pytest.mark.parametrize("dato, msg", [
    ([{"tipo": "acelerar", "desde": 1}], "tipo 'acelerar' no soportado"),
    ([{"tipo": "quitar", "desde": 3, "hasta": 2}], "debe ser mayor que 'desde'"),
    ([{"tipo": "recortar", "desde": 1}], "hasta: falta este campo"),
    ([{"tipo": "subtitulo", "en": 1, "de": "...", "a": "x"}], "no trae ninguna palabra"),
    ({"otra": 1}, "se esperaba una lista"),
])
def test_un_cambio_mal_escrito_da_un_mensaje_claro(dato, msg):
    with pytest.raises(cambios.CambioError, match=msg):
        cambios.leer(dato)


# ---------- quitar / recortar ----------
def test_quitar_2_s_de_un_clip_de_30_s_deja_28_s():
    pieces = [(5.0, 15.0), (20.0, 40.0)]  # el clip entregado: 0-10 s = 5-15 del original, 10-30 s = 20-40
    receta, nuevas, pausas = _aplicar([{"tipo": "quitar", "desde": 12, "hasta": 14}], pieces)
    assert abs(_dur(nuevas, pausas) - 28) < 1e-6
    assert nuevas == [(5.0, 15.0), (20.0, 22.0), (24.0, 40.0)]
    assert receta.piezas == nuevas and receta.keep is None


def test_quitar_que_cruza_una_union_toca_las_dos_piezas():
    receta, nuevas, _ = _aplicar([{"tipo": "quitar", "desde": 9, "hasta": 11}], [(5.0, 15.0), (20.0, 40.0)])
    assert nuevas == [(5.0, 14.0), (21.0, 40.0)]


def test_recortar_deja_solo_el_tramo_pedido():
    _, nuevas, pausas = _aplicar([{"tipo": "recortar", "desde": 8, "hasta": 13}], [(5.0, 15.0), (20.0, 40.0)])
    assert nuevas == [(13.0, 15.0), (20.0, 23.0)] and abs(_dur(nuevas, pausas) - 5) < 1e-6


def test_recortar_y_quitar_juntos_usan_los_tiempos_del_clip_entregado():
    lista = [{"tipo": "quitar", "desde": 2, "hasta": 3}, {"tipo": "recortar", "desde": 1, "hasta": 6}]
    _, nuevas, _ = _aplicar(lista, [(0.0, 10.0)])
    assert nuevas == [(1.0, 2.0), (3.0, 6.0)]


def test_las_pausas_se_mueven_con_su_pieza_y_la_receta_las_reconoce():
    pieces, pausas = [(0.0, 4.0), (6.0, 10.0)], {0: 1.0}  # clip: 0-4 voz, 4-5 pausa, 5-9 voz
    receta, nuevas, np_ = _aplicar([{"tipo": "quitar", "desde": 1, "hasta": 2}], pieces, pausas)
    assert nuevas == [(0.0, 1.0), (2.0, 4.0), (6.0, 10.0)] and np_ == {1: 1.0}
    assert asignar_pausas(receta, nuevas) == np_  # la receta guardada reproduce lo mismo
    _, nuevas2, np2 = _aplicar([{"tipo": "quitar", "desde": 4.5, "hasta": 6}], pieces, pausas)
    assert nuevas2 == [(0.0, 4.0), (7.0, 10.0)] and np2 == {0: 0.5}


def test_un_tiempo_fuera_del_clip_da_error_claro():
    with pytest.raises(cambios.CambioError, match=r"queda fuera del clip, que dura 30 s"):
        _aplicar([{"tipo": "quitar", "desde": 29, "hasta": 31}], [(0.0, 30.0)])
    with pytest.raises(cambios.CambioError, match="no queda nada"):
        _aplicar([{"tipo": "quitar", "desde": 0, "hasta": 30}], [(0.0, 30.0)])
    # un final un pelo despues del final del clip se acepta como el final
    _, nuevas, _ = _aplicar([{"tipo": "quitar", "desde": 28, "hasta": 30.03}], [(0.0, 30.0)])
    assert nuevas == [(0.0, 28.0)]


# ---------- subtitulo ----------
PALABRAS = [("Hola", 0.2, 0.5), ("a", 0.5, 0.6), ("todos.", 0.6, 1.0), ("Hoy", 3.0, 3.3), ("hablamos", 3.3, 3.8),
            ("de", 3.8, 3.9), ("todos", 3.9, 4.3), ("los", 4.3, 4.5), ("temas.", 4.5, 5.0)]


def test_subtitulo_cambia_solo_esa_palabra_del_bloque():
    pieces = [(0.0, 1.2), (2.8, 5.2)]
    receta = Receta(piezas=pieces)
    antes = subs.bloques(PALABRAS, receta.tramos, pieces, receta, TPL.subtitulos.max_caracteres_bloque)
    en = antes[1][1] + 0.1  # dentro del segundo bloque, que tambien dice «todos»
    nueva, np_, pz = _aplicar([{"tipo": "subtitulo", "en": en, "de": "todos", "a": "todas"}], pieces,
                              words=PALABRAS, receta=receta)
    assert np_ == pieces
    despues = subs.bloques(PALABRAS, nueva.tramos, np_, nueva, TPL.subtitulos.max_caracteres_bloque, pz)
    assert [t for t, _, _ in despues] == [t.replace("de todos", "de todas") for t, _, _ in antes]
    assert despues[0][0] == "Hola a todos." and "todas" in despues[1][0]


def test_subtitulo_conserva_la_puntuacion_y_avisa_si_no_esta_la_palabra():
    pieces = [(0.0, 1.2)]
    receta = Receta(piezas=pieces)
    nueva, np_, pz = _aplicar([{"tipo": "subtitulo", "en": 0.5, "de": "Todos", "a": "ustedes"}], pieces,
                              words=PALABRAS, receta=receta)
    assert subs.bloques(PALABRAS, nueva.tramos, np_, nueva, 30, pz)[0][0] == "Hola a ustedes."
    with pytest.raises(cambios.CambioError, match="no encontre «perro» en el subtitulo del segundo 0,5"):
        _aplicar([{"tipo": "subtitulo", "en": 0.5, "de": "perro", "a": "gato"}], pieces, words=PALABRAS,
                 receta=receta)


# ---------- CLI con video sintetico ----------
def _ffmpeg_ok() -> bool:
    if not shutil.which("ffmpeg"):
        return False
    f = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True).stdout
    return all(x in f for x in (" subtitles ", " loudnorm ", " alimiter "))


necesita_ffmpeg = pytest.mark.skipif(not _ffmpeg_ok(), reason="requiere FFmpeg con subtitles/loudnorm/alimiter")


def _duracion(mp4: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)],
                         capture_output=True, text=True).stdout
    return float(out.strip())


@pytest.fixture
def entorno(tmp_path, monkeypatch):
    """kenny sin LUT, en chico y rapido (la prueba mide tiempos, no calidad)."""
    tdir = tmp_path / "templates"
    (tdir / "musica").mkdir(parents=True)
    d = yaml.safe_load((RAIZ / "templates" / "kenny.yaml").read_text(encoding="utf-8"))
    d["color"]["lut"] = []
    d["formato"].update(ancho=320, alto=240)
    d["subtitulos"]["tamano"] = 20
    d["salida"]["preset"] = "ultrafast"
    (tdir / "kenny.yaml").write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    monkeypatch.setenv("TEMPLATES_DIR", str(tdir))
    monkeypatch.setenv("WORK_DIR", str(tmp_path / "work"))
    v = tmp_path / "v.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=320x240:rate=30:duration=31",
                    "-f", "lavfi", "-i", "sine=f=220:d=31", "-shortest", "-c:v", "libx264", "-preset", "ultrafast",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", str(v)], check=True)
    (tmp_path / "r.json").write_text(json.dumps({"nombre": "clip", "piezas": [[0.5, 30.5]]}), encoding="utf-8")
    (tmp_path / "t.json").write_text(json.dumps({"words": [{"word": "Hola", "start": 0.6, "end": 0.9},
                                                           {"word": "mundo.", "start": 1.0, "end": 1.4}]}),
                                     encoding="utf-8")
    return tmp_path


def _editar(t: Path, lista, *extra) -> int:
    c = t / "c.json"
    c.write_text(json.dumps(lista), encoding="utf-8")
    return cli.main(["editar", "--video", str(t / "v.mp4"), "--receta", str(t / "r.json"), "--plantilla", "kenny",
                     "--salida", str(t / "out.mp4"), "--transcripcion", str(t / "t.json"), "--cambios", str(c), *extra])


@necesita_ffmpeg
def test_cli_quitar_2_s_de_30_s_entrega_28_s_y_guarda_la_receta(entorno, capsys):
    rec = entorno / "r2.json"
    code = _editar(entorno, {"cambios": [{"tipo": "quitar", "desde": 10, "hasta": 12},
                                         {"tipo": "nota", "en": 3, "texto": "mas energia"}]},
                   "--guardar-receta", str(rec))
    texto = capsys.readouterr().out
    assert code == 0, texto
    assert abs(_duracion(entorno / "out.mp4") - 28) < 0.15
    assert "Cambios aplicados: 1 quitar, 1 nota" in texto and "quedan para el Editor" in texto
    assert json.loads(rec.read_text(encoding="utf-8"))["piezas"] == [[0.5, 10.5], [12.5, 30.5]]


@necesita_ffmpeg
def test_cli_tiempo_fuera_del_clip_sale_con_1_y_sin_traza(entorno, capsys):
    code = _editar(entorno, [{"tipo": "recortar", "desde": 25, "hasta": 40}])
    err = capsys.readouterr().err
    assert code == 1 and "Traceback" not in err
    assert "No se pudieron aplicar los cambios" in err and "dura 30 s" in err
    assert not (entorno / "out.mp4").exists()


def test_cli_cambios_mal_escritos_no_renderizan(tmp_path, capsys):
    (tmp_path / "v.mp4").write_bytes(b"x")
    (tmp_path / "r.json").write_text(json.dumps({"piezas": [[0, 1]]}), encoding="utf-8")
    (tmp_path / "t.json").write_text(json.dumps({"words": [{"word": "Hola", "start": 0, "end": 1}]}), encoding="utf-8")
    code = _editar(tmp_path, [{"tipo": "acelerar"}])
    assert code == 1 and "Cambios invalidos: cambio 1: tipo 'acelerar' no soportado" in capsys.readouterr().err
