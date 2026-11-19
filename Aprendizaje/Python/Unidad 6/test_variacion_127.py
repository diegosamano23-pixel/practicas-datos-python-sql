import unittest
import pandas as pd
from evaluacion_ventas_127 import leer_archivo, validar_archivo, resumen_archivo

class PruebasVentas(unittest.TestCase):
    def test_registros_periodo1(self):
        inicio = pd.to_datetime("2026-07-01")
        final = pd.to_datetime("2026-09-01")
        detalle = "127_detalle_pedidos.csv"
        catalogo = "127_catalogo_productos.csv"
        detalle, catalogo = leer_archivo(detalle, catalogo)
        detalle_c = detalle.copy()
        catalogo_c = catalogo.copy()
        aceptadas, rechazadas = validar_archivo(detalle, catalogo, inicio, final)
        aceptadas_c = aceptadas.copy()
        rechazadas_c = rechazadas.copy()
        resumen_men, resumen_cat = resumen_archivo(aceptadas)
        self.assertTrue(len(aceptadas) + len(rechazadas) == 17)
        self.assertEqual(aceptadas["captura_id"].nunique(), 10)
        self.assertEqual(len(rechazadas), 7)
        self.assertEqual(aceptadas["pedido_id"].nunique(), 8)
        self.assertEqual(aceptadas['cantidad_validada'].sum(), 23)
        self.assertEqual(aceptadas['importe'].sum(), 620)
        self.assertIn(17, rechazadas["captura_id"].values)
        self.assertTrue(sorted(pd.concat([aceptadas, rechazadas], ignore_index= True)["captura_id"]) == sorted(detalle["captura_id"]))
        self.assertEqual(pd.concat([aceptadas, rechazadas], ignore_index= True)["captura_id"].nunique(), 17)
        self.assertTrue(detalle.equals(detalle_c) & catalogo.equals(catalogo_c))
        self.assertTrue(aceptadas.equals(aceptadas_c) & rechazadas.equals(rechazadas_c))
        self.assertEqual(len(resumen_men), 2)
        self.assertIn(pd.Period("2026-07", freq="M"), resumen_men["periodo"].values)
        self.assertIn(pd.Period("2026-08", freq="M"), resumen_men["periodo"].values)

    def test_registros_periodo2 (self):
        inicio = pd.to_datetime("2026-07-01")
        final = pd.to_datetime("2026-10-01")
        detalle = "127_detalle_pedidos.csv"
        catalogo = "127_catalogo_productos.csv"
        detalle, catalogo = leer_archivo(detalle, catalogo)
        detalle_c = detalle.copy()
        catalogo_c = catalogo.copy()
        aceptadas, rechazadas = validar_archivo(detalle, catalogo, inicio, final)
        aceptadas_c = aceptadas.copy()
        rechazadas_c = rechazadas.copy()
        resumen_men, resumen_cat = resumen_archivo(aceptadas)
        self.assertTrue(len(aceptadas) + len(rechazadas) == 17)
        self.assertEqual(aceptadas["captura_id"].nunique(), 11)
        self.assertEqual(len(rechazadas), 6)
        self.assertEqual(aceptadas["pedido_id"].nunique(), 9)
        self.assertEqual(aceptadas['cantidad_validada'].sum(), 24)
        self.assertEqual(aceptadas['importe'].sum(), 720)
        self.assertIn(17, aceptadas["captura_id"].values)
        self.assertEqual(pd.concat([aceptadas, rechazadas], ignore_index= True)["captura_id"].nunique(), 17)
        self.assertTrue(sorted(pd.concat([aceptadas, rechazadas], ignore_index= True)["captura_id"]) == sorted(detalle["captura_id"]))
        self.assertTrue(detalle.equals(detalle_c) & catalogo.equals(catalogo_c))
        self.assertTrue(aceptadas.equals(aceptadas_c) & rechazadas.equals(rechazadas_c))
        self.assertEqual(len(resumen_men), 3)
        self.assertIn(pd.Period("2026-07", freq="M"), resumen_men["periodo"].values)
        self.assertIn(pd.Period("2026-08", freq="M"), resumen_men["periodo"].values)
        self.assertIn(pd.Period("2026-09", freq="M"), resumen_men["periodo"].values)
        self.assertTrue(((resumen_men['periodo'] == pd.Period("2026-09", freq = "M")) & (resumen_men['pedidos_distintos'] == 1) & (resumen_men['unidades'] == 1) & (resumen_men['importe_total'] == 100)).any())
