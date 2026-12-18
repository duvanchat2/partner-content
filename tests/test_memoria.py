"""Fase 2 del Editor maestro: memoria de edicion (senales, reglas aprendidas y su resumen)."""
import json
from pathlib import Path

import pytest

from app import cli, memoria

DIA = 86400.0
T0 = 1_800_000_000.0


def _c(tmp_path: Path) -> Path:
    c = tmp_path / "cliente"
    c.mkdir()
    return c


# ---------- senales ----------
def test_anotar_guarda_una_linea_con_los_campos_y_tapa_los_datos_privados(tmp_path):
    c = _c(tmp_path)
    r = memoria.anotar(c, "cambios", "pieza-7", "zoom", "pidio menos zoom; escribe a ana@correo.com o llama al 300 123 4567 "
                       "o mira https://x.co/abc", ahora=T0)
    fila = json.loads((c / "estilo" / "feedback.jsonl").read_text(encoding="utf-8").splitlines()[0])
    assert fila["tipo"] == "cambios" and fila["tema"] == "zoom" and fila["pieza"] == "pieza-7" and fila["ts"] == int(T0)
    assert "ana@correo.com" not in fila["nota"] and "300 123" not in fila["nota"] and "https" not in fila["nota"]
    assert fila["nota"].count("[dato privado]") == 3 and r["total"] == 1


def test_anotar_rechaza_tipos_y_temas_que_no_existen_y_recorta_la_nota(tmp_path):
    c = _c(tmp_path)
    with pytest.raises(memoria.Rechazo):
        memoria.anotar(c, "otra-cosa")
    with pytest.raises(memoria.Rechazo):
        memoria.anotar(c, "cambios", tema="inventado")
    memoria.anotar(c, "cambios", nota="x" * 500)
    assert len(json.loads((c / "estilo" / "feedback.jsonl").read_text(encoding="utf-8"))["nota"]) == memoria.MAX_NOTA


def test_el_archivo_conserva_solo_las_ultimas_senales(tmp_path, monkeypatch):
    c = _c(tmp_path)
    monkeypatch.setattr(memoria, "MAX_SENALES", 5)
    for i in range(9):
        memoria.anotar(c, "aprobada", f"p{i}", ahora=T0 + i)
    filas = [json.loads(x) for x in (c / "estilo" / "feedback.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [f["pieza"] for f in filas] == ["p4", "p5", "p6", "p7", "p8"]


def test_una_linea_danada_del_archivo_no_rompe_el_resumen(tmp_path):
    c = _c(tmp_path)
    memoria.anotar(c, "cambios", tema="zoom", ahora=T0)
    with (c / "estilo" / "feedback.jsonl").open("a", encoding="utf-8") as f:
        f.write("esto no es json\n[1,2]\n")
    assert memoria.resumen(c, ahora=T0 + DIA)["senales"] == 1


# ---------- resumen ----------
def test_tres_cambios_del_mismo_tema_proponen_una_regla_con_su_evidencia(tmp_path):
    c = _c(tmp_path)
    for i in range(3):
        memoria.anotar(c, "cambios", f"p{i}", "zoom", f"menos zoom {i}", ahora=T0 + i * DIA)
    memoria.anotar(c, "cambios", "p9", "gancho", ahora=T0)       # solo uno: no alcanza
    memoria.anotar(c, "aprobada", "p10", "zoom", ahora=T0)        # lo aprobado no cuenta como queja
    r = memoria.resumen(c, ahora=T0 + 5 * DIA)
    assert [x["tema"] for x in r["candidatos"]] == ["zoom"]
    assert r["candidatos"][0]["veces"] == 3 and r["candidatos"][0]["notas"][0] == "menos zoom 0"
    assert r["por_tipo"] == {"cambios": 4, "aprobada": 1} and r["aprobadas_pct"] == 20


def test_lo_viejo_no_cuenta_y_lo_que_el_cliente_ya_rechazo_no_se_vuelve_a_proponer(tmp_path):
    c = _c(tmp_path)
    for i in range(3):
        memoria.anotar(c, "descartada", f"v{i}", "musica", ahora=T0 - 90 * DIA)   # hace 90 dias
    assert memoria.resumen(c, ahora=T0)["candidatos"] == []
    for i in range(3):
        memoria.anotar(c, "cambios", f"n{i}", "ritmo", ahora=T0 - DIA)
    assert [x["tema"] for x in memoria.resumen(c, ahora=T0)["candidatos"]] == ["ritmo"]
    memoria.anotar(c, "regla_no", "regla-1", "ritmo", ahora=T0 - 3600)           # dijo que no a esa regla
    r = memoria.resumen(c, ahora=T0)
    assert r["candidatos"] == [] and r["rechazados_recientes"] == ["ritmo"]


def test_un_tema_ya_cubierto_por_una_regla_lo_dice(tmp_path):
    c = _c(tmp_path)
    memoria.reglas_agregar(c, "Zoom suave de 1,1 en la frase de enfasis", "pedido", ahora=T0)
    for i in range(3):
        memoria.anotar(c, "cambios", f"p{i}", "zoom", ahora=T0)
    assert memoria.resumen(c, ahora=T0 + DIA)["candidatos"][0]["cubierto_por_reglas"] == [1]


# ---------- reglas ----------
def test_agregar_listar_y_el_archivo_queda_legible(tmp_path):
    c = _c(tmp_path)
    r = memoria.reglas_agregar(c, "Marco REC en todos los videos", "pedido del cliente", ahora=T0)
    assert r["agregada"] and r["regla"]["n"] == 1 and r["regla"]["origen"] == "pedido del cliente"
    memoria.reglas_agregar(c, "Subtitulos grandes abajo", ahora=T0)
    md = (c / "estilo" / "reglas.md").read_text(encoding="utf-8")
    assert "- Marco REC en todos los videos · origen: pedido del cliente · fecha: " in md
    lst = memoria.reglas_listar(c)
    assert [x["texto"] for x in lst["reglas"]] == ["Marco REC en todos los videos", "Subtitulos grandes abajo"]
    assert lst["total"] == 2 and lst["tope"] == 30


def test_las_reglas_de_antes_a_mano_se_leen_y_se_conservan(tmp_path):
    c = _c(tmp_path)
    (c / "estilo").mkdir()
    (c / "estilo" / "reglas.md").write_text("# Reglas\n\n- No me pongas zoom\nRotulo de hora en los videos de rutina\n",
                                            encoding="utf-8")
    assert [x["texto"] for x in memoria.reglas_listar(c)["reglas"]] == [
        "No me pongas zoom", "Rotulo de hora en los videos de rutina"]
    memoria.reglas_agregar(c, "Gancho de 4 palabras", ahora=T0)
    assert len(memoria.reglas_listar(c)["reglas"]) == 3


def test_no_duplica_ni_con_otras_mayusculas_o_tildes_ni_si_una_contiene_a_la_otra(tmp_path):
    c = _c(tmp_path)
    memoria.reglas_agregar(c, "Música baja mientras hablo", ahora=T0)
    for repetida in ("MUSICA BAJA MIENTRAS HABLO", "música baja mientras hablo siempre"):
        r = memoria.reglas_agregar(c, repetida, ahora=T0)
        assert r["agregada"] is False and "ya existe" in r["motivo"]
    assert memoria.reglas_listar(c)["total"] == 1


def test_tope_de_reglas_y_texto_demasiado_corto(tmp_path, monkeypatch):
    c = _c(tmp_path)
    monkeypatch.setattr(memoria, "MAX_REGLAS", 3)
    for i in range(3):
        memoria.reglas_agregar(c, f"regla numero {i}: cosa distinta {i * 7}", ahora=T0)
    with pytest.raises(memoria.Rechazo, match="retira alguna"):
        memoria.reglas_agregar(c, "una regla mas que no cabe", ahora=T0)
    with pytest.raises(memoria.Rechazo, match="corta"):
        memoria.reglas_agregar(_c(tmp_path / "otro") if False else c, "ok", ahora=T0)


def test_la_regla_se_guarda_como_texto_plano_sin_formato_ni_datos_privados(tmp_path):
    c = _c(tmp_path)
    r = memoria.reglas_agregar(c, "Llama a 300 123 4567 o `rm -rf`\n{\\fs500} ana@x.com <script>", ahora=T0)
    t = r["regla"]["texto"]
    assert "ana@x.com" not in t and "300 123" not in t and "`" not in t and "{" not in t and "<" not in t and "\n" not in t
    assert len(memoria.reglas_agregar(c, "x" * 600, ahora=T0)["regla"]["texto"]) <= memoria.MAX_TEXTO


def test_retirar_deja_constancia_y_no_pierde_nada(tmp_path):
    c = _c(tmp_path)
    memoria.reglas_agregar(c, "Marco REC en todos los videos", ahora=T0)
    memoria.reglas_agregar(c, "Zoom suave en la frase clave", ahora=T0)
    r = memoria.reglas_retirar(c, n=1, motivo="ya no lo quiere", ahora=T0)
    assert r["retirada"]["texto"] == "Marco REC en todos los videos" and r["quedan"] == 1
    assert [x["texto"] for x in memoria.reglas_listar(c)["reglas"]] == ["Zoom suave en la frase clave"]
    ret = (c / "estilo" / "reglas-retiradas.md").read_text(encoding="utf-8")
    assert "Marco REC en todos los videos" in ret and "motivo: ya no lo quiere" in ret
    with pytest.raises(memoria.Rechazo):
        memoria.reglas_retirar(c, n=9)
    with pytest.raises(memoria.Rechazo):
        memoria.reglas_retirar(c)


def test_avisa_de_reglas_que_parecen_contradecirse(tmp_path):
    c = _c(tmp_path)
    memoria.reglas_agregar(c, "Zoom suave en la frase clave", ahora=T0)
    r = memoria.reglas_agregar(c, "Nunca uses zoom en mis videos", ahora=T0)
    assert r["agregada"] and r["posibles_contradicciones"] == [[1, 2]]
    assert memoria.reglas_listar(c)["posibles_contradicciones"] == [[1, 2]]
    memoria.reglas_agregar(c, "Musica baja mientras hablo", ahora=T0)
    assert memoria.reglas_listar(c)["posibles_contradicciones"] == [[1, 2]]   # la musica no choca con el zoom


# ---------- por la linea de comandos ----------
def test_cli_de_punta_a_punta(tmp_path, capsys):
    c = _c(tmp_path)
    assert cli.main(["feedback-anotar", "--carpeta", str(c), "--tipo", "cambios", "--tema", "zoom", "--pieza", "p1",
                     "--nota", "menos zoom"]) == 0
    assert json.loads(capsys.readouterr().out)["anotada"]["tema"] == "zoom"
    assert cli.main(["feedback-anotar", "--carpeta", str(c), "--tipo", "no-existe"]) == 1
    assert "tipo invalido" in capsys.readouterr().err
    assert cli.main(["reglas-agregar", "--carpeta", str(c), "--texto", "Zoom suave en la frase clave", "--origen", "3 cambios"]) == 0
    assert json.loads(capsys.readouterr().out)["agregada"] is True
    assert cli.main(["reglas-listar", "--carpeta", str(c)]) == 0
    assert json.loads(capsys.readouterr().out)["total"] == 1
    assert cli.main(["feedback-resumen", "--carpeta", str(c)]) == 0
    assert json.loads(capsys.readouterr().out)["senales"] == 1
    assert cli.main(["reglas-retirar", "--carpeta", str(c), "--n", "1", "--motivo", "prueba"]) == 0
    assert json.loads(capsys.readouterr().out)["quedan"] == 0
    assert cli.main(["reglas-retirar", "--carpeta", str(c), "--n", "1"]) == 1


def test_una_palabra_que_termina_en_no_no_cuenta_como_negacion(tmp_path):
    c = _c(tmp_path)
    memoria.reglas_agregar(c, "Zoom suave en uno de cada tres videos", ahora=T0)
    r = memoria.reglas_agregar(c, "Zoom suave en la frase clave", ahora=T0)
    assert r["agregada"] and r["posibles_contradicciones"] == []
