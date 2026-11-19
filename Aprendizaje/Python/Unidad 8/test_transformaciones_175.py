import pytest
from transformaciones_175 import normalizar_codigo

def test_normalizar_0():
    assert normalizar_codigo(" p101 ") == "P101"
def test_normalizar_1():
    assert normalizar_codigo("a") == "A"
def test_rechaza_0():
    with pytest.raises(ValueError):
        normalizar_codigo("")
def test_normalizar_3():
    with pytest.raises(ValueError):
            normalizar_codigo(" ")
