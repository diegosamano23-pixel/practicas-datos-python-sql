import unittest
from calculos_producto import calcular_totales

class PruebaCantidad1(unittest.TestCase):
    def test_lista(self):
        productos = [
            {"nombre": "Lápiz", "cantidad": 3, "precio": 4.5},
            {"nombre": "Cuaderno", "cantidad": 2, "precio": 25},
            {"nombre": "Goma", "cantidad": 1, "precio": 6.5}
            ]
        resultados = calcular_totales(productos)
        self.assertEqual(resultados, (70,3))
class PruebaCantidad2(unittest.TestCase):
    def test_lista(self):
        productos = [{"nombre": "Cuaderno", "cantidad": 2, "precio": 25}]
        resultado = calcular_totales(productos)
        self.assertEqual(resultado, (50,1))
class PruebaCantidad3(unittest.TestCase):
    def test_lista(self):
        productos = []
        resultados = calcular_totales(productos)
        self.assertEqual(resultados, (0,0))
