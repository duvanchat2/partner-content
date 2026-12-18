"""Subcomandos de la ronda con nombre fijo (hora, copiar, borrar-propuesta, entregar): solo tocan la carpeta del cliente
y `entregar` exige la revision de fotogramas hecha. Sin FFmpeg: los archivos son sinteticos."""
import json
from pathlib import Path

import pytest

from app import cli, entrega


@pytest.fixture
def cliente(tmp_path):
    c = tmp_path / "clientes" / "demo"
    (c / "CONTENIDO" / "Listos").mkdir(parents=True)
    (c / "trabajo" / "borrador").mkdir(parents=True)
    (c / "trabajo" / "revision" / "01 CLIP").mkdir(parents=True)
    (c / "estilo").mkdir()
    return c


def _clip(c: Path) -> Path:
    f = c / "trabajo" / "borrador" / "01 CLIP.mp4"
    f.write_bytes(b"clip-sintetico")
    return f


def _revision(c: Path, hojas=3, abiertas=3, resultado="limpio", en_disco=3):
    d = c / "trabajo" / "revision" / "01 CLIP"
    for i in range(1, en_disco + 1):
        (d / f"hoja-{i:02d}.jpg").write_bytes(b"x")
    (d / "revision.json").write_text(json.dumps({"hojas": hojas, "abiertas": abiertas, "resultado": resultado}), encoding="utf-8")
    return d


def test_hora_imprime_milisegundos_y_fecha(capsys):
    assert cli.main(["hora"]) == 0
    ms, fecha = capsys.readouterr().out.split()
    assert ms.isdigit() and len(ms) == 13
    assert len(fecha) == 10 and fecha[4] == "-" and fecha[7] == "-"


def test_copiar_dentro_de_la_carpeta(cliente):
    o = cliente / "estilo" / "propuesta-1.yaml"
    o.write_text("a: 1", encoding="utf-8")
    d = cliente / "estilo" / "plantilla.yaml"
    assert cli.main(["copiar", "--origen", str(o), "--destino", str(d), "--carpeta", str(cliente)]) == 0
    assert d.read_text(encoding="utf-8") == "a: 1" and o.is_file()


def test_copiar_rechaza_salir_de_la_carpeta(cliente, tmp_path):
    o = cliente / "estilo" / "propuesta-1.yaml"
    o.write_text("a: 1", encoding="utf-8")
    afuera = tmp_path / "afuera.yaml"
    assert cli.main(["copiar", "--origen", str(o), "--destino", str(afuera), "--carpeta", str(cliente)]) == 1
    assert not afuera.exists()
    ajeno = tmp_path / "ajeno.txt"
    ajeno.write_text("privado", encoding="utf-8")
    assert cli.main(["copiar", "--origen", str(ajeno), "--destino", str(cliente / "x.txt"), "--carpeta", str(cliente)]) == 1
    assert not (cliente / "x.txt").exists()


def test_copiar_rechaza_rutas_con_puntos_que_escapan(cliente, tmp_path):
    o = cliente / "estilo" / "propuesta-1.yaml"
    o.write_text("a: 1", encoding="utf-8")
    dest = cliente / "estilo" / ".." / ".." / "escapa.yaml"
    assert cli.main(["copiar", "--origen", str(o), "--destino", str(dest), "--carpeta", str(cliente)]) == 1
    assert not (tmp_path / "clientes" / "escapa.yaml").exists()


def test_borrar_propuesta_solo_propuestas(cliente):
    p = cliente / "estilo" / "propuesta-2.yaml"
    p.write_text("x", encoding="utf-8")
    activa = cliente / "estilo" / "plantilla.yaml"
    activa.write_text("y", encoding="utf-8")
    assert cli.main(["borrar-propuesta", "--propuesta", str(p), "--carpeta", str(cliente)]) == 0
    assert not p.exists()
    assert cli.main(["borrar-propuesta", "--propuesta", str(activa), "--carpeta", str(cliente)]) == 1
    assert activa.is_file()
    otro = cliente / "CONTENIDO" / "Listos" / "propuesta-9.yaml"
    otro.write_text("z", encoding="utf-8")
    assert cli.main(["borrar-propuesta", "--propuesta", str(otro), "--carpeta", str(cliente)]) == 1
    assert otro.is_file()


def test_entregar_con_revision_completa(cliente):
    b = _clip(cliente)
    rev = _revision(cliente)
    destino = cliente / "CONTENIDO" / "Listos" / "01 CLIP.mp4"
    assert cli.main(["entregar", "--borrador", str(b), "--listos", str(destino),
                     "--revision", str(rev), "--carpeta", str(cliente)]) == 0
    assert destino.read_bytes() == b"clip-sintetico" and b.is_file()


def test_entregar_acepta_quite_el_tramo(cliente):
    b = _clip(cliente)
    rev = _revision(cliente, resultado="quite el tramo 12-18")
    destino = cliente / "CONTENIDO" / "Listos" / "01 CLIP.mp4"
    assert cli.main(["entregar", "--borrador", str(b), "--listos", str(destino),
                     "--revision", str(rev), "--carpeta", str(cliente)]) == 0


@pytest.mark.parametrize("kw", [
    {"abiertas": 2},                       # no abrio todas las hojas
    {"hojas": 2, "abiertas": 2},           # dice 2 hojas y hay 3 en la carpeta
    {"resultado": "bloqueado"},            # se vio algo privado
    {"resultado": "ok"},                   # resultado inventado
    {"hojas": 0, "abiertas": 0, "en_disco": 0},
])
def test_entregar_rechaza_revision_incompleta(cliente, kw):
    b = _clip(cliente)
    rev = _revision(cliente, **kw)
    destino = cliente / "CONTENIDO" / "Listos" / "01 CLIP.mp4"
    assert cli.main(["entregar", "--borrador", str(b), "--listos", str(destino),
                     "--revision", str(rev), "--carpeta", str(cliente)]) == 1
    assert not destino.exists()


def test_entregar_sin_revision_json(cliente):
    b = _clip(cliente)
    destino = cliente / "CONTENIDO" / "Listos" / "01 CLIP.mp4"
    rev = cliente / "trabajo" / "revision" / "01 CLIP"
    assert cli.main(["entregar", "--borrador", str(b), "--listos", str(destino),
                     "--revision", str(rev), "--carpeta", str(cliente)]) == 1
    assert not destino.exists()


def test_entregar_solo_a_listos(cliente):
    b = _clip(cliente)
    rev = _revision(cliente)
    otro = cliente / "estilo" / "01 CLIP.mp4"
    assert cli.main(["entregar", "--borrador", str(b), "--listos", str(otro),
                     "--revision", str(rev), "--carpeta", str(cliente)]) == 1
    assert not otro.exists()


def test_rechazo_es_una_excepcion_propia():
    with pytest.raises(entrega.Rechazo):
        entrega.revision_hecha(Path("no-existe"))


# ---------- retirar-clip (Fase 2: el Revisor encontro algo en un clip ya entregado) ----------
def test_retirar_clip_lo_saca_de_listos_y_lo_guarda_sin_borrarlo(cliente, capsys):
    clip = cliente / "CONTENIDO" / "Listos" / "01 CLIP.mp4"
    clip.write_bytes(b"clip-con-algo-privado")
    assert cli.main(["retirar-clip", "--clip", str(clip), "--carpeta", str(cliente)]) == 0
    r = json.loads(capsys.readouterr().out)
    guardado = cliente / "trabajo" / "rechazados" / "01 CLIP.mp4"
    assert r["retirado"] == str(guardado.resolve()) and guardado.read_bytes() == b"clip-con-algo-privado"
    assert not clip.exists()
    clip.write_bytes(b"otro")                                  # el mismo nombre otra vez: no pisa el anterior
    assert cli.main(["retirar-clip", "--clip", str(clip), "--carpeta", str(cliente)]) == 0
    assert (cliente / "trabajo" / "rechazados" / "01 CLIP-2.mp4").read_bytes() == b"otro" and guardado.exists()


def test_retirar_clip_solo_de_listos_y_dentro_de_la_carpeta_del_cliente(cliente, tmp_path, capsys):
    borrador = _clip(cliente)
    assert cli.main(["retirar-clip", "--clip", str(borrador), "--carpeta", str(cliente)]) == 1   # no esta en Listos
    assert "Solo se retiran clips de CONTENIDO/Listos" in capsys.readouterr().err and borrador.exists()
    fuera = tmp_path / "fuera.mp4"
    fuera.write_bytes(b"x")
    assert cli.main(["retirar-clip", "--clip", str(fuera), "--carpeta", str(cliente)]) == 1
    assert fuera.exists()
    assert cli.main(["retirar-clip", "--clip", str(cliente / "CONTENIDO" / "Listos" / "no-existe.mp4"),
                     "--carpeta", str(cliente)]) == 1
