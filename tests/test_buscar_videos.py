"""Fase 1 del Editor maestro: buscar los videos del cliente y traerlos a Crudos, con reglas fijas."""
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

import pytest

from app import cli, videos

AHORA = 1_800_000_000.0   # reloj fijo de las pruebas


def _archivo(ruta: Path, contenido: bytes = b"video", hace_s: float = 3600) -> Path:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_bytes(contenido)
    os.utime(ruta, (AHORA - hace_s, AHORA - hace_s))
    return ruta


def _cliente(tmp_path: Path, carpetas_videos=None) -> Path:
    c = tmp_path / "cliente"
    (c / "CONTENIDO" / "Crudos").mkdir(parents=True)
    cfg = {"url": "x", "cid": "demo"}
    if carpetas_videos is not None:
        cfg["carpetas_videos"] = [str(x) for x in carpetas_videos]
    (c / "creator-os.local.json").write_text(json.dumps(cfg), encoding="utf-8")
    return c


def _nombres(lista):
    return [v["nombre"] for v in lista]


def _buscar(carpetas, **kw):
    kw.setdefault("ahora", AHORA)
    kw.setdefault("con_duracion", False)
    return videos.buscar([Path(c) for c in carpetas], **kw)


# ---------- buscar ----------
def test_devuelve_solo_videos_recientes_del_mas_nuevo_al_mas_viejo(tmp_path):
    d = tmp_path / "Descargas"
    _archivo(d / "viejo.mp4", hace_s=3 * 86400)
    _archivo(d / "nuevo.MOV", hace_s=600)
    _archivo(d / "medio.mkv", hace_s=86400)
    _archivo(d / "muy-viejo.mp4", hace_s=60 * 86400)          # fuera de los 30 dias
    _archivo(d / "notas.pdf")                                   # no es video
    _archivo(d / "foto.jpg")
    assert _nombres(_buscar([d])) == ["nuevo.MOV", "medio.mkv", "viejo.mp4"]


def test_ignora_lo_que_se_esta_copiando_y_las_carpetas_del_sistema(tmp_path):
    d = tmp_path / "Descargas"
    _archivo(d / "listo.mp4")
    _archivo(d / "a-medias.mp4.part")
    _archivo(d / "baja.crdownload")
    _archivo(d / "temporal.tmp")
    _archivo(d / "copiandose.mp4", hace_s=3)                    # cambio hace 3 s: todavia se copia
    _archivo(d / "AppData" / "Local" / "cache.mp4")
    _archivo(d / "node_modules" / "x" / "demo.mp4")
    _archivo(d / ".git" / "v.mp4")
    _archivo(d / "Windows" / "sistema.mp4")
    assert _nombres(_buscar([d])) == ["listo.mp4"]


def test_nombre_sin_importar_mayusculas_tildes_ni_extension_y_con_varios(tmp_path):
    d = tmp_path / "v"
    _archivo(d / "Grabación-12-Dic.mp4", hace_s=100)
    _archivo(d / "grabacion-13-dic.mov", hace_s=200)
    _archivo(d / "otro.mp4")
    assert _nombres(_buscar([d], nombre="GRABACION")) == ["Grabación-12-Dic.mp4", "grabacion-13-dic.mov"]
    assert _nombres(_buscar([d], nombre="12-dic")) == ["Grabación-12-Dic.mp4"]
    assert _buscar([d], nombre="no-existe") == []


def test_respeta_el_maximo_y_no_repite_un_mismo_archivo(tmp_path):
    d = tmp_path / "v"
    for i in range(6):
        _archivo(d / f"v{i}.mp4", hace_s=100 + i)
    assert len(_buscar([d], max_n=3)) == 3
    assert len(_buscar([d, d, d / "."], max_n=10)) == 6        # la misma carpeta varias veces: sin duplicados


def test_no_sigue_enlaces_simbolicos(tmp_path):
    fuera = tmp_path / "privado"
    _archivo(fuera / "secreto.mp4")
    d = tmp_path / "v"
    d.mkdir()
    try:
        (d / "enlace").symlink_to(fuera, target_is_directory=True)
        (d / "atajo.mp4").symlink_to(fuera / "secreto.mp4")
    except (OSError, NotImplementedError):
        pytest.skip("este sistema no deja crear enlaces simbolicos")
    assert _buscar([d]) == []


def test_no_modifica_nada(tmp_path):
    d = tmp_path / "v"
    _archivo(d / "a.mp4")
    _archivo(d / "sub" / "b.mov")

    def foto():
        return sorted((str(p), p.stat().st_size, p.stat().st_mtime) for p in d.rglob("*"))
    antes = foto()
    _buscar([d])
    assert foto() == antes


def test_marca_si_la_carpeta_esta_autorizada(tmp_path):
    aut, otra = tmp_path / "aut", tmp_path / "otra"
    _archivo(aut / "a.mp4", hace_s=10_000)
    _archivo(otra / "b.mp4", hace_s=20_000)
    r = {v["nombre"]: v["autorizada"] for v in _buscar([aut, otra], autorizadas=[aut])}
    assert r == {"a.mp4": True, "b.mp4": False}


def test_la_duracion_sale_de_ffprobe_y_es_null_si_no_se_puede_leer(tmp_path):
    d = tmp_path / "v"
    _archivo(d / "falso.mp4")
    assert videos.buscar([d], ahora=AHORA)[0]["duracion_s"] is None
    if shutil.which("ffmpeg"):
        real = d / "real.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=blue:s=64x64:d=2:r=10",
                        "-pix_fmt", "yuv420p", str(real)], check=True)
        os.utime(real, (AHORA - 50, AHORA - 50))
        assert {v["nombre"]: v["duracion_s"] for v in videos.buscar([d], ahora=AHORA)}["real.mp4"] == pytest.approx(2.0, abs=0.3)


# ---------- autorizar ----------
def test_autorizar_guarda_la_carpeta_y_no_la_repite(tmp_path):
    c = _cliente(tmp_path)
    d = tmp_path / "Mis videos"
    d.mkdir()
    r = videos.autorizar(c, d)
    assert r["ya_estaba"] is False and r["carpetas_videos"] == [str(d.resolve())]
    assert videos.autorizar(c, d)["ya_estaba"] is True
    cfg = json.loads((c / "creator-os.local.json").read_text(encoding="utf-8"))
    assert cfg["carpetas_videos"] == [str(d.resolve())] and cfg["cid"] == "demo"   # lo demas queda igual


def test_autorizar_rechaza_carpetas_que_no_existen_o_son_demasiado_amplias(tmp_path):
    c = _cliente(tmp_path)
    with pytest.raises(videos.Rechazo):
        videos.autorizar(c, tmp_path / "no-existe")
    with pytest.raises(videos.Rechazo):
        videos.autorizar(c, Path(tmp_path.anchor))                    # la raiz del disco
    sistema = tmp_path / "AppData"
    sistema.mkdir()
    with pytest.raises(videos.Rechazo):
        videos.autorizar(c, sistema)
    with pytest.raises(videos.Rechazo):
        videos.autorizar(tmp_path / "sin-instalar", tmp_path)


# ---------- traer ----------
def test_traer_copia_a_crudos_conserva_la_fecha_y_no_toca_el_original(tmp_path):
    d = tmp_path / "Descargas"
    c = _cliente(tmp_path, [d])
    o = _archivo(d / "mi video.mp4", b"x" * 5000, hace_s=7200)
    antes = (o.read_bytes(), o.stat().st_mtime)
    r = videos.traer(o, c)
    destino = c / "CONTENIDO" / "Crudos" / "mi video.mp4"
    assert r["copiado"] is True and Path(r["ruta"]) == destino
    assert destino.read_bytes() == antes[0] and destino.stat().st_mtime == pytest.approx(antes[1], abs=2)
    assert (o.read_bytes(), o.stat().st_mtime) == antes             # el original sigue igual


def test_traer_no_duplica_y_si_el_nombre_choca_con_otro_contenido_agrega_un_numero(tmp_path):
    d = tmp_path / "v"
    c = _cliente(tmp_path, [d])
    o = _archivo(d / "clip.mp4", b"a" * 3000)
    videos.traer(o, c)
    r = videos.traer(o, c)
    assert r["copiado"] is False and "ya estaba" in r["motivo"]
    otro = _archivo(tmp_path / "v" / "sub" / "clip.mp4", b"b" * 3000)  # mismo nombre, otro contenido
    r2 = videos.traer(otro, c)
    assert r2["copiado"] is True and Path(r2["ruta"]).name == "clip-2.mp4"
    assert sorted(p.name for p in (c / "CONTENIDO" / "Crudos").iterdir()) == ["clip-2.mp4", "clip.mp4"]


def test_traer_solo_de_carpetas_autorizadas_salvo_que_el_cliente_senale_el_archivo(tmp_path):
    c = _cliente(tmp_path)
    o = _archivo(tmp_path / "Escritorio" / "v.mp4")
    with pytest.raises(videos.Rechazo, match="no autorizo"):
        videos.traer(o, c)                                           # la ronda, sola, no puede
    assert videos.traer(o, c, confirmado=True)["copiado"] is True    # el cliente lo senalo


def test_traer_rechaza_lo_que_no_es_video_enlaces_y_videos_ya_en_crudos(tmp_path):
    d = tmp_path / "v"
    c = _cliente(tmp_path, [d])
    with pytest.raises(videos.Rechazo, match="Solo se copian videos"):
        videos.traer(_archivo(d / "claves.txt"), c, confirmado=True)
    with pytest.raises(videos.Rechazo):
        videos.traer(d / "no-existe.mp4", c)
    en_crudos = _archivo(c / "CONTENIDO" / "Crudos" / "ya.mp4")
    assert videos.traer(en_crudos, c)["copiado"] is False
    try:
        (d / "atajo.mp4").symlink_to(en_crudos)
    except (OSError, NotImplementedError):
        return
    with pytest.raises(videos.Rechazo):
        videos.traer(d / "atajo.mp4", c)


def test_traer_pide_confirmar_los_videos_muy_grandes_y_revisa_el_espacio(tmp_path, monkeypatch):
    d = tmp_path / "v"
    c = _cliente(tmp_path, [d])
    o = _archivo(d / "grande.mp4", b"g" * 4000)
    monkeypatch.setattr(videos, "GRANDE_GB", 1e-6)                   # 1 KB cuenta como «grande»
    with pytest.raises(videos.Rechazo, match="--acepto-grande"):
        videos.traer(o, c)
    assert videos.traer(o, c, acepto_grande=True)["copiado"] is True
    otro = _archivo(d / "otro.mp4", b"o" * 4000)
    monkeypatch.setattr(videos.shutil, "disk_usage", lambda p: shutil._ntuple_diskusage(100, 99, 1))
    with pytest.raises(videos.Rechazo, match="espacio"):
        videos.traer(otro, c, acepto_grande=True)


# ---------- por la linea de comandos ----------
def test_cli_buscar_autorizar_y_traer(tmp_path, capsys):
    d = tmp_path / "Descargas"
    c = _cliente(tmp_path)
    o = _archivo(d / "mi-ultimo.mp4")
    os.utime(o, (time.time() - 3600, time.time() - 3600))             # hace una hora, con el reloj real (el filtro de dias)
    assert cli.main(["buscar-videos", "--carpeta", str(c), "--extra", str(d)]) == 0
    r = json.loads(capsys.readouterr().out)
    assert _nombres(r["videos"]) == ["mi-ultimo.mp4"] and r["videos"][0]["autorizada"] is False
    assert cli.main(["traer-video", "--origen", str(o), "--carpeta", str(c)]) == 1    # sin autorizar: no
    assert "no autorizo" in capsys.readouterr().err
    assert cli.main(["autorizar-carpeta", "--carpeta", str(c), "--ruta", str(d)]) == 0
    capsys.readouterr()
    assert cli.main(["traer-video", "--origen", str(o), "--carpeta", str(c)]) == 0
    assert json.loads(capsys.readouterr().out)["copiado"] is True
    assert cli.main(["buscar-videos", "--carpeta", str(c), "--nombre", "ULTIMO"]) == 0
    r = json.loads(capsys.readouterr().out)
    assert _nombres(r["videos"]) == ["mi-ultimo.mp4"]                 # el original y su copia en Crudos salen una sola vez
    assert r["videos"][0]["autorizada"] is True and r["videos"][0]["en_crudos"] is True and r["videos"][0]["copias"] == 2


def test_carpeta_escrita_en_el_chat_con_espacios_y_otros_archivos(tmp_path, capsys):
    """0.3.56 · El cliente escribe en el chat la ruta de una carpeta suya («VIDEOS DEL LOCAL»): se listan solo sus
    videos (los documentos no se tocan), salen como no autorizados y, con su sí, pasan a autorizados."""
    c = _cliente(tmp_path)
    d = tmp_path / "Escritorio" / "VIDEOS DEL LOCAL"
    for nombre in ("recorrido lobby.mp4", "fachada.MOV"):
        _archivo(d / nombre)
        os.utime(d / nombre, (time.time() - 3600, time.time() - 3600))
    _archivo(d / "guion.docx", b"texto privado")
    _archivo(d / "precios.pdf", b"x")
    antes = {p.name: p.read_bytes() for p in d.iterdir()}
    assert cli.main(["buscar-videos", "--carpeta", str(c), "--extra", str(d)]) == 0
    r = json.loads(capsys.readouterr().out)
    assert sorted(_nombres(r["videos"])) == ["fachada.MOV", "recorrido lobby.mp4"]
    assert all(v["autorizada"] is False for v in r["videos"])
    assert cli.main(["autorizar-carpeta", "--carpeta", str(c), "--ruta", str(d)]) == 0
    capsys.readouterr()
    assert cli.main(["buscar-videos", "--carpeta", str(c)]) == 0      # ya sin --extra: viene de carpetas_videos
    assert all(v["autorizada"] for v in json.loads(capsys.readouterr().out)["videos"])
    assert {p.name: p.read_bytes() for p in d.iterdir()} == antes   # nada se movio ni cambio


def test_una_ruta_que_no_existe_no_rompe_la_busqueda(tmp_path, capsys):
    c = _cliente(tmp_path)
    assert cli.main(["buscar-videos", "--carpeta", str(c), "--extra", str(tmp_path / "no" / "existe")]) == 0
    assert json.loads(capsys.readouterr().out)["videos"] == []
