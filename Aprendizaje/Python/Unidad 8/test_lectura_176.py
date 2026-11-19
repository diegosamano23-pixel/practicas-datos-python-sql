import pytest
from lectura_176 import iterar_codigos

def test_prueba_1(tmp_path):
    ruta = tmp_path / "pedidos.txt"
    ruta.write_text("  p101  \n\n   \n p102\n", encoding="utf-8")
    assert list(iterar_codigos(ruta)) == ["P101", "P102"]

def test_prueba_2(tmp_path):
    ruta = tmp_path / "pedidos.txt"
    ruta.write_text("")
    assert list(iterar_codigos(ruta)) == []

def test_prueba_3(tmp_path):
    ruta = tmp_path / "pedidos.txt"
    with pytest.raises(FileNotFoundError):
        next(iterar_codigos(ruta))
