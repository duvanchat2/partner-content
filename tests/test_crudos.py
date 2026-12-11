"""0.3.39 · `cli.py crudos`: la lista de CONTENIDO/Crudos que la ronda deja en vivo/crudos."""
import json
import os
import time

from app import cli


def _f(carpeta, nombre, mb=0.1, hace=0):
    p = carpeta / nombre
    p.write_bytes(b"0" * int(mb * 1048576))
    t = time.time() - hace
    os.utime(p, (t, t))
    return p


def test_lista_videos_mas_nuevo_primero_e_ignora_lo_demas(tmp_path):
    _f(tmp_path, "viejo.mp4", hace=3600)
    _f(tmp_path, "nuevo.MOV", hace=10)
    _f(tmp_path, "copiando.mp4.part")
    _f(tmp_path, "descarga.crdownload")
    _f(tmp_path, "notas.txt")
    _f(tmp_path, ".oculto.mp4")
    (tmp_path / "sub").mkdir()
    L = cli.listar_crudos(tmp_path, con_duracion=False)
    assert [x["nombre"] for x in L] == ["nuevo.MOV", "viejo.mp4"]
    assert L[0]["peso_mb"] == 0.1 and L[0]["fecha"][:2] == "20"


def test_limite_y_carpeta_inexistente(tmp_path):
    for i in range(5):
        _f(tmp_path, f"v{i}.mp4", hace=i)
    assert len(cli.listar_crudos(tmp_path, limite=3, con_duracion=False)) == 3
    assert cli.listar_crudos(tmp_path / "no-existe") == []


def test_comando_imprime_json_sin_configuracion(tmp_path, capsys):
    _f(tmp_path, "grabacion-12-dic.mp4")
    assert cli.main(["crudos", "--carpeta", str(tmp_path), "--sin-duracion"]) == 0
    d = json.loads(capsys.readouterr().out)
    assert d["items"][0]["nombre"] == "grabacion-12-dic.mp4"
    assert d["ruta"].endswith(tmp_path.name)


def test_duracion_cero_si_no_es_un_video_legible(tmp_path):
    p = _f(tmp_path, "roto.mp4")
    assert cli._duracion_s(p) == 0.0


def test_carpeta_inexistente_da_error(tmp_path, capsys):
    assert cli.main(["crudos", "--carpeta", str(tmp_path / "x")]) == 1
    assert "No existe" in capsys.readouterr().err
