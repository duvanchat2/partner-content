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


# ---------- 0.3.42 · la lista se lee de nuevo en cada vuelta: nuevos, borrados y renombrados ----------
def test_nuevos_borrados_y_renombrados(tmp_path, capsys):
    crudos = tmp_path / "Crudos"
    crudos.mkdir()
    estado = tmp_path / "estado.json"
    _f(crudos, "viejo.mp4", mb=0.1, hace=900)
    p = _f(crudos, "grabacion.mp4", mb=0.3, hace=800)
    args = ["crudos", "--carpeta", str(crudos), "--sin-duracion", "--guardar", str(estado)]
    assert cli.main(args) == 0
    capsys.readouterr()
    # `viejo` se borra, `grabacion` se renombra (mismo peso y fecha), llega uno nuevo
    (crudos / "viejo.mp4").unlink()
    p.rename(crudos / "caso real.mp4")
    _f(crudos, "otro.mp4", mb=0.2, hace=5)
    antes = int(time.time() * 1000)
    assert cli.main(args) == 0
    d = json.loads(capsys.readouterr().out)
    assert d["at"] >= antes - 1000                      # hora de la revision
    assert sorted(x["nombre"] for x in d["items"]) == ["caso real.mp4", "otro.mp4"]
    assert d["cambios"] == {"nuevos": ["otro.mp4"], "borrados": ["viejo.mp4"],
                            "renombrados": [{"de": "grabacion.mp4", "a": "caso real.mp4"}]}
    # nada de uso interno en lo que va a la base
    assert all(not k.startswith("_") for x in d["items"] for k in x)
    # el estado guardado es el de ahora: otra vuelta sin cambios no inventa cambios
    assert cli.main(args) == 0
    assert json.loads(capsys.readouterr().out)["cambios"] == {"nuevos": [], "borrados": [], "renombrados": []}


def test_sin_estado_previo_todo_es_nuevo(tmp_path, capsys):
    _f(tmp_path, "a.mp4")
    assert cli.main(["crudos", "--carpeta", str(tmp_path), "--sin-duracion", "--guardar", str(tmp_path / "x" / "e.json")]) == 0
    assert json.loads(capsys.readouterr().out)["cambios"]["nuevos"] == ["a.mp4"]
