import unittest
from extraer_clima import obtener_temperatura

class TestPositivo(unittest.TestCase):
    def test_dato(self):
        datos = {'latitude': 28.639805, 'longitude': -106.06404, 'generationtime_ms': 0.015854835510253906, 'utc_offset_seconds': -21600, 'timezone': 'America/Chihuahua', 'timezone_abbreviation': 'GMT-6', 'elevation': 1444.0, 'current_units': {'time': 'iso8601', 'interval': 'seconds', 'temperature_2m': '°C'}, 'current': {'time': '2026-10-21T19:30', 'interval': 900, 'temperature_2m': 21.6}}
        temperatura = obtener_temperatura(datos)
        self.assertEqual(temperatura, (21.6, "°C"))

class TestCero(unittest.TestCase):
    def test_dato(self):
        datos = {'latitude': 28.639805, 'longitude': -106.06404, 'generationtime_ms': 0.015854835510253906, 'utc_offset_seconds': -21600, 'timezone': 'America/Chihuahua', 'timezone_abbreviation': 'GMT-6', 'elevation': 1444.0, 'current_units': {'time': 'iso8601', 'interval': 'seconds', 'temperature_2m': '°C'}, 'current': {'time': '2026-10-21T19:30', 'interval': 900, 'temperature_2m': 0}}
        temperatura = obtener_temperatura(datos)
        self.assertEqual(temperatura, (0, "°C"))

class TestNegativo(unittest.TestCase):
    def test_dato(self):
        datos = {'latitude': 28.639805, 'longitude': -106.06404, 'generationtime_ms': 0.015854835510253906, 'utc_offset_seconds': -21600, 'timezone': 'America/Chihuahua', 'timezone_abbreviation': 'GMT-6', 'elevation': 1444.0, 'current_units': {'time': 'iso8601', 'interval': 'seconds', 'temperature_2m': '°C'}, 'current': {'time': '2026-10-21T19:30', 'interval': 900, 'temperature_2m': -5}}
        temperatura = obtener_temperatura(datos)
        self.assertEqual(temperatura, (-5, "°C"))


class TestNulo(unittest.TestCase):
    def test_dato(self):
        datos = {'latitude': 28.639805, 'longitude': -106.06404, 'generationtime_ms': 0.015854835510253906, 'utc_offset_seconds': -21600, 'timezone': 'America/Chihuahua', 'timezone_abbreviation': 'GMT-6', 'elevation': 1444.0, 'current_units': {'time': 'iso8601', 'interval': 'seconds', 'temperature_2m': '°C'}, 'current': {'time': '2026-10-21T19:30', 'interval': 900,}}
        with self.assertRaises(KeyError):
            obtener_temperatura(datos)
