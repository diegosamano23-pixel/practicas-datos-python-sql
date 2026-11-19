def leer_estado(ruta):
    return ruta.read_text(encoding="utf-8").strip()


def test_estado_activo(tmp_path):
    ruta = tmp_path / "estado.txt"
    ruta.write_text("activo\n", encoding="utf-8")
    assert leer_estado(ruta) == "activo"


def test_estado_pausado(tmp_path):
    ruta = tmp_path / "estado.txt"
    assert not ruta.exists()
    ruta.write_text("pausado\n", encoding="utf-8")
    assert leer_estado(ruta) == "pausado"
