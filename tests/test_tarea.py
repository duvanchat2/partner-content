"""0.3.42 · La tarea programada de la ronda apunta a la carpeta del cliente que se instala."""
import json

from app import cli, tarea

ESPERADA = "C:/Users/ana/OneDrive/Documentos/CreatorOS/clientes/ana_ai"


def test_apunta_a_la_carpeta_correcta_con_barras_o_invertidas():
    assert tarea.revisar(f"Corre la ronda de la oficina para el cliente de la carpeta `{ESPERADA}` y sigue sus pasos.", ESPERADA)["ok"]
    assert tarea.revisar(r"Corre la ronda para la carpeta C:\Users\ana\OneDrive\Documentos\CreatorOS\clientes\ana_ai.", ESPERADA)["ok"]


def test_apunta_a_otro_cliente_lo_dice_y_propone_corregir():
    """Informe de pruebas: la tarea de la ronda estaba apuntada a la carpeta de otro cliente."""
    r = tarea.revisar(r"Corre la ronda de la oficina para la carpeta C:\Users\ana\OneDrive\Documentos\CreatorOS\clientes\otro_cliente", ESPERADA)
    assert not r["ok"] and r["apunta_a"] == "otro_cliente"
    assert "otro_cliente" in r["mensaje"] and "ana_ai" in r["mensaje"] and "si del equipo" in r["mensaje"]


def test_no_confunde_un_cliente_con_prefijo_parecido():
    assert not tarea.revisar(ESPERADA + "_viejo", ESPERADA)["ok"]


def test_sin_carpeta_o_con_otra_ruta():
    assert not tarea.revisar("Corre la ronda de la oficina", ESPERADA)["ok"]
    r = tarea.revisar("Corre la ronda para D:/otra/cosa", ESPERADA)
    assert not r["ok"] and "D:/otra/cosa".lower() in r["mensaje"].lower()


def test_comando_revisar_tarea(capsys):
    assert cli.main(["revisar-tarea", "--texto", f"ronda para {ESPERADA}", "--carpeta", ESPERADA]) == 0
    capsys.readouterr()
    assert cli.main(["revisar-tarea", "--texto", "ronda para C:/Users/ana/OneDrive/Documentos/CreatorOS/clientes/otro", "--carpeta", ESPERADA]) == 1
    assert json.JSONDecoder().raw_decode(capsys.readouterr().out)[0]["apunta_a"] == "otro"
