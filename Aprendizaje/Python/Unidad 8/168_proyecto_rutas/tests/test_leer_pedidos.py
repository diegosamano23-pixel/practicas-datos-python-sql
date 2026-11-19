from src.leer_pedidos import leer_pedidos
import unittest

class TestPedidos(unittest.TestCase):
    def test_tamano(self):
        self.assertEqual(leer_pedidos(), ["P101", "P102", "P103"])
