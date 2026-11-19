import unittest
from src.cantidades import convertir_cantidad

class PruebaNum(unittest.TestCase):
    def test_texto(self):
        self.assertEqual(convertir_cantidad(" 8 "), 8)
        self.assertEqual(convertir_cantidad(" 0 "), 0)
        with self.assertRaises(ValueError):
            convertir_cantidad("3.5")
        with self.assertRaises(ValueError):
            convertir_cantidad("-2")
