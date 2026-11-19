# Ejercicio 169. Contratos de funciones

En un pipeline, una función puede recibir el texto de un archivo y entregar un número al siguiente paso. Si quien llama a la función sabe qué puede enviar, qué va a recibir y qué errores puede manejar, puede usarla sin adivinar. A ese acuerdo le llamamos **contrato de la función**.

La anotación `minutos: int` documenta el tipo esperado de la entrada y `-> int` documenta el tipo esperado de retorno. Python permite usar estas anotaciones como ayuda para leer el código y para que el editor compruebe tipos. Para rechazar un valor inválido durante la ejecución necesitas validarlo. Un **docstring** es el texto que va al principio del cuerpo de la función para documentar su comportamiento. [Python, anotaciones de tipos](https://docs.python.org/3.14/library/typing.html).

## Ejemplo y entorno

Este ejemplo convierte minutos enteros a segundos. El cero es válido y una cantidad negativa genera un `ValueError`. `unittest` viene con Python. Puedes guardar el ejemplo en un archivo de prueba aparte y ejecutarlo con `py ejemplo_duracion.py`.

```python
import unittest

def minutos_a_segundos(minutos: int) -> int:
    """Convierte minutos enteros no negativos en segundos."""
    if minutos < 0:
        raise ValueError("Los minutos deben ser cero o más.")
    return minutos * 60

class TestDuracion(unittest.TestCase):
    def test_conversion(self):
        self.assertEqual(minutos_a_segundos(2), 120)

    def test_minutos_negativos(self):
        with self.assertRaises(ValueError):
            minutos_a_segundos(-1)

if __name__ == "__main__":
    unittest.main()
```

`raise` lanza la excepción. En la segunda prueba, `assertRaises` comprueba que la llamada dentro del bloque genera `ValueError`. Si la función devuelve un valor en ese caso, la prueba falla. [Python, unittest.assertRaises](https://docs.python.org/3.14/library/unittest.html#unittest.TestCase.assertRaises).

## Tu práctica

Crea `169_contratos_funciones` dentro de Unidad 8. Reutiliza la separación del 168 con `src/__init__.py` vacío, `src/cantidades.py` y `tests/test_cantidades.py`. Las entradas de prueba serán cadenas escritas en el test.

1. En `cantidades.py` escribe una función con la firma `def convertir_cantidad(texto: str) -> int:`. Documenta con un docstring que recibe texto, devuelve un entero mayor o igual que cero y lanza `ValueError` si el texto no representa un entero válido o si representa uno negativo.
2. Usa `int(texto)` para convertir. La conversión admite espacios alrededor del entero y lanza `ValueError` para texto como `"3.5"`. Después valida el caso negativo. Deja que el error llegue a quien llamó a la función.
3. En el test importa con `from src.cantidades import convertir_cantidad`. Comprueba `" 8 "` → `8` y `"0"` → `0`. Con `assertRaises`, comprueba que `"3.5"` y `"-2"` generan `ValueError`.
4. Desde la raíz de `169_contratos_funciones`, ejecuta `py -m unittest discover -s tests -v`. Si tienes un entorno virtual activado, puedes usar `python` en lugar de `py`.

- ¿Qué le comunica `-> int` a quien usa la función y qué parte del código rechaza `"-2"`?
- ¿Qué pasaría con la prueba de `"-2"` si la función devolviera cero para esa entrada?
