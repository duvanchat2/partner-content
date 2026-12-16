"""0.3.42 · revisar-tramo (frases completas y llamado) y fotogramas (revision antes de entregar)."""
import json
import shutil
import subprocess

import pytest

from app import cli, tramo

# Transcripcion de ejemplo (segundos del video original). Frases: 0-5.7, 6.0-10.6, 11.9-14.9, 15.2-20.0, 20.4-23.0 (llamado)
PALABRAS = []


def _ws(texto: str, t0: float, paso: float = 0.4):
    t = t0
    for w in texto.split():
        PALABRAS.append({"word": w, "start": round(t, 2), "end": round(t + paso - 0.05, 2)})
        t += paso
    return t


@pytest.fixture(autouse=True)
def _limpia():
    PALABRAS.clear()
    _ws("Entonces si ya instalaste OpenCLAW y ya tienes tus agentes.", 0.7)        # ~0.7-5.1
    _ws("Pero no sabes como organizarlos todavia.", 6.0)                           # 6.0-8.8
    _ws("Tengo un prompt que te detalla todo el organigrama.", 11.9)               # 11.9-16.3
    _ws("Y asi cada agente sabe su tarea.", 17.4)                                  # 17.4-19.8
    _ws("Comenta PROMPT y te lo mando.", 21.0)                                     # 21.0-23.0
    yield


def _t():
    return {"words": list(PALABRAS)}


def test_clip_en_frases_completas_con_llamado_pasa():
    r = tramo.revisar([(11.8, 23.6)], PALABRAS, "Comenta PROMPT")
    assert r["errores"] == [], r
    assert r["llamado"]["incluido"] is True


def test_empezar_a_mitad_de_frase_es_error():
    r = tramo.revisar([(13.0, 23.6)], PALABRAS)         # arranca en «prompt», mitad de la frase de 11.9
    assert any("empieza a mitad de frase" in e for e in r["errores"]), r


def test_terminar_a_mitad_de_frase_es_error():
    r = tramo.revisar([(11.8, 15.0)], PALABRAS)
    assert any("termina a mitad de frase" in e for e in r["errores"]), r


def test_el_corte_no_parte_una_palabra():
    w = next(x for x in PALABRAS if x["word"] == "prompt")
    r = tramo.revisar([(11.8, (w["start"] + w["end"]) / 2)], PALABRAS)
    assert any("parte la palabra" in e for e in r["errores"]), r


def test_la_muletilla_del_arranque_no_cuenta_como_mitad_de_frase():
    # «Entonces» es muletilla: el clip puede empezar en «si», que abre la frase real
    w = next(x for x in PALABRAS if x["word"] == "si")
    r = tramo.revisar([(w["start"] - 0.1, 8.9)], PALABRAS)
    assert not any("empieza a mitad" in e for e in r["errores"]), r


def test_si_el_video_tiene_llamado_y_el_clip_no_lo_trae_es_error():
    r = tramo.revisar([(11.8, 20.2)], PALABRAS, "Comenta PROMPT")
    assert any("llamado" in e and "no lo trae completo" in e for e in r["errores"]), r
    assert r["llamado"]["incluido"] is False


def test_llamado_cortado_a_la_mitad_es_error():
    r = tramo.revisar([(11.8, 22.0)], PALABRAS, "Comenta PROMPT")
    assert any("llamado" in e for e in r["errores"]), r


def test_sin_llamado_en_el_video_lo_dice_en_los_avisos():
    PALABRAS[:] = [w for w in PALABRAS if w["start"] < 20.0]
    r = tramo.revisar([(11.8, 20.2)], PALABRAS)
    assert r["errores"] == [] and r["llamado"] is None
    assert any("no tiene llamado" in a for a in r["avisos"]), r


def test_varios_tramos_avisa_de_las_uniones():
    r = tramo.revisar([(0.6, 5.3), (11.8, 23.6)], PALABRAS)
    assert any("une 2 tramos" in a for a in r["avisos"]), r


def test_comando_revisar_tramo(tmp_path, capsys):
    (tmp_path / "T.json").write_text(json.dumps(_t()), encoding="utf-8")
    (tmp_path / "R.json").write_text(json.dumps({"C1": {"nombre": "01 X", "keep": [[13.0, 23.2]]}}), encoding="utf-8")
    args = ["revisar-tramo", "--receta", str(tmp_path / "R.json"), "--transcripcion", str(tmp_path / "T.json"),
            "--llamado", "Comenta PROMPT"]
    assert cli.main(args) == 1
    d = json.loads(capsys.readouterr().out.split("\nListo")[0])
    assert d["ok"] is False and any("empieza a mitad de frase" in e for e in d["clips"]["C1"]["errores"])
    (tmp_path / "R.json").write_text(json.dumps({"C1": {"nombre": "01 X", "keep": [[11.8, 23.6]]}}), encoding="utf-8")
    assert cli.main(args) == 0


def test_comando_con_archivo_que_no_existe(tmp_path, capsys):
    assert cli.main(["revisar-tramo", "--receta", str(tmp_path / "no.json"), "--transcripcion", str(tmp_path / "t.json")]) == 1
    assert "no existe" in capsys.readouterr().err


# ---------- fotogramas ----------
@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="falta ffmpeg")
def test_fotogramas_saca_hojas_e_indice(tmp_path, capsys):
    clip = tmp_path / "clip.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=320x568:d=14:r=10",
                    "-pix_fmt", "yuv420p", str(clip)], check=True)
    sal = tmp_path / "fotos"
    assert cli.main(["fotogramas", "--video", str(clip), "--salida", str(sal), "--cada", "1", "--segundos", "3.5"]) == 0
    d = json.loads((sal / "indice.json").read_text(encoding="utf-8"))
    assert [len(h["segundos"]) for h in d["hojas"]] == [12, 2]              # 14 fotogramas en hojas de 12
    assert d["hojas"][0]["segundos"][:3] == [0.0, 1.0, 2.0]
    assert (sal / "hoja-01.jpg").stat().st_size > 1000 and (sal / "hoja-02.jpg").is_file()
    assert (sal / "detalle-003.50.jpg").is_file()


def test_fotogramas_con_video_que_no_existe(tmp_path, capsys):
    assert cli.main(["fotogramas", "--video", str(tmp_path / "no.mp4"), "--salida", str(tmp_path / "f")]) == 1
    assert "no existe" in capsys.readouterr().err


def test_volver_a_empezar_tras_un_respiro_es_un_arranque_limpio():
    """«Lo primero que deberias, [respiro] lo primero que deberias de realizar...»: el clip empieza en la segunda toma."""
    PALABRAS[:] = []
    _ws("Lo primero que deberias,", 54.3, 0.3)
    _ws("lo primero que deberias de realizar antes de hacer cualquier instalacion.", 56.2)
    r = tramo.revisar([(56.1, 59.9)], PALABRAS)
    assert not any("empieza a mitad" in e for e in r["errores"]), r


def test_el_llamado_se_encuentra_aunque_haya_palabras_en_medio():
    """«Comenta la palabra prompt y te envio...»: el guion dice «Comenta prompt»."""
    PALABRAS[:] = []
    _ws("Es tener toda la arquitectura lista.", 60.2)
    _ws("Comenta la palabra prompt y te envio el prompt que te ayuda.", 67.35, 0.35)
    r = tramo.revisar([(60.0, 68.0)], PALABRAS, "Comenta prompt")
    assert r["llamado"] and r["llamado"]["texto"].startswith("Comenta la palabra prompt")
    assert any("no lo trae completo" in e for e in r["errores"]), r
    r = tramo.revisar([(60.0, 73.0)], PALABRAS, "Comenta prompt")
    assert r["errores"] == [] and r["llamado"]["incluido"] is True, r


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="falta ffmpeg")
@pytest.mark.parametrize("cada", ["12", "30", "600"])
def test_fotogramas_con_cada_mayor_que_el_video_saca_el_primero(tmp_path, cada):
    """Prueba de la 0.3.46: `--cada 30` en un video de 12 s daba error de FFmpeg (-22) y no salia ningun cuadro."""
    clip = tmp_path / "corto.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=320x568:d=12:r=10",
                    "-pix_fmt", "yuv420p", str(clip)], check=True)
    sal = tmp_path / "fotos"
    assert cli.main(["fotogramas", "--video", str(clip), "--salida", str(sal), "--cada", cada]) == 0
    d = json.loads((sal / "indice.json").read_text(encoding="utf-8"))
    assert [h["segundos"] for h in d["hojas"]] == [[0.0]] and (sal / "hoja-01.jpg").stat().st_size > 1000
