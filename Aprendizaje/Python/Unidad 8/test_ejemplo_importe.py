import pytest


def calcular_importe(cantidad: int, precio_unitario: int) -> int:
    if cantidad < 0:
        raise ValueError("La cantidad debe ser mayor o igual a cero")
    return cantidad * precio_unitario


def test_calcula_importe():
    assert calcular_importe(3, 12) == 36


def test_rechaza_cantidad_negativa():
    with pytest.raises(ValueError):
        calcular_importe(-1, 12)
