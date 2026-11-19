import unittest
import pandas as pd
from funciones_ventas_125 import preparar_ventas, resumir_ventas

class PruebasVentas(unittest.TestCase):
    def test_registros(self):
        tabla1 = pd.DataFrame([{"pedido_id": "1", "fecha": "2026-10-28", "importe":"100", "importe_revisado": 100},
                  {"pedido_id": "2", "fecha": "2026-10-27", "importe":"200", "importe_revisado": 200}])
        aceptados, rechazados = preparar_ventas(tabla1)
        ventas = resumir_ventas(aceptados)
        self.assertEqual(ventas["registros"],2)
        self.assertEqual(ventas['importe_total'], 300)
        self.assertAlmostEqual(ventas['media'], 150)
        self.assertAlmostEqual(ventas['mediana'], 150)
        self.assertEqual(rechazados.empty, True)

    def test_registros_inv(self):
        tabla1 = pd.DataFrame([{"pedido_id": "1", "fecha": "2026-10-28", "importe":"100", "importe_revisado": 100},
                          {"pedido_id": "2", "fecha": "2026-10-27", "importe":"-5", "importe_revisado": -5},
                          {"pedido_id": "3", "fecha": "2026-10-27", "importe":"error", "importe_revisado": "error"},
                          {"pedido_id": "4", "fecha": "2026-02-31", "importe":"200", "importe_revisado": 50}])
        aceptados, rechazados = preparar_ventas(tabla1)
        self.assertEqual(aceptados["pedido_id"].count(), 1)
        self.assertEqual(rechazados["pedido_id"].count(), 3)
        self.assertEqual(len(aceptados)+len(rechazados), len(tabla1))

    def test_registros_vacio(self):
        tabla1 = pd.DataFrame({"pedido_id":[], "fecha":[], "importe_revisado":[]})
        aceptados, rechazados = preparar_ventas(tabla1)
        ventas = resumir_ventas(aceptados)
        self.assertEqual(ventas["registros"],0)
        self.assertEqual(ventas['importe_total'], 0)
        self.assertIsNone(ventas['media'])
        self.assertIsNone(ventas['mediana'])

    def test_registros_iguales(self):
        tabla1 = pd.DataFrame([{"pedido_id": "1", "fecha": "2026-10-28", "importe":"100", "importe_revisado": 100},
                  {"pedido_id": "2", "fecha": "2026-10-27", "importe":"200", "importe_revisado": 200}])
        tabla2 = tabla1.copy()
        aceptadas, rechazadas = preparar_ventas(tabla1)
        self.assertTrue(tabla1.equals(tabla2))
