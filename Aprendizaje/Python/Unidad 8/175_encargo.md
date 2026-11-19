# Ejercicio 175. Pruebas de transformaciones con pytest

En el 172 usaste `.strip()` para limpiar cada línea. Ahora vas a escribir una función pequeña que transforme un código de pedido y pruebas que comprueben lo que devuelve. Una **prueba unitaria** comprueba una pieza del programa con una entrada y un comportamiento esperado. Un **caso de frontera** comprueba el límite de una regla, como el código válido más corto.

## Entorno

`pytest` es un paquete externo. Desde la carpeta Unidad 8, instala y comprueba el paquete con el Python del entorno que ya existe en la carpeta padre.

```powershell
& "..\.venv\Scripts\python.exe" -m pip install pytest
& "..\.venv\Scripts\python.exe" -m pytest --version
```

`-m pip` instala el paquete para ese Python y `-m pytest` lo ejecuta desde ese mismo entorno. [Guía de inicio de pytest](https://docs.pytest.org/en/stable/getting-started.html).

## Ejemplo

Guarda el siguiente bloque como `test_ejemplo_importe.py` en Unidad 8. La función recibe una cantidad y un precio unitario, devuelve el importe y lanza `ValueError` si la cantidad es negativa.

```python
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
```

- `pytest` encuentra funciones cuyo nombre empieza con `test_` dentro de archivos como `test_ejemplo_importe.py`. Puedes escribir las pruebas como funciones, sin una clase de `unittest.TestCase`.
- `assert resultado == esperado` comprueba un resultado. Si son distintos, pytest muestra la comparación que falló.
- `with pytest.raises(ValueError):` pasa si el bloque lanza la excepción esperada. Si el bloque termina sin lanzar ninguna, la prueba falla. [Guía de inicio de pytest](https://docs.pytest.org/en/stable/getting-started.html).

```powershell
& "..\.venv\Scripts\python.exe" -m pytest -q .\test_ejemplo_importe.py
```

`-q` reduce el detalle de la salida. Debes ver `2 passed`. Si quieres ver un fallo, cambia temporalmente `36` por `35`, ejecuta la prueba y vuelve a dejar `36`.

## Tu práctica

1. Crea `transformaciones_175.py` con una función `normalizar_codigo(codigo: str) -> str`. Su contrato es recibir texto, quitar espacios de los extremos y convertirlo a mayúsculas. Si el código queda vacío al quitarle los espacios, debe lanzar `ValueError`.
2. Crea `test_transformaciones_175.py`. Importa `pytest` y la función con `from transformaciones_175 import normalizar_codigo`. Escribe cuatro pruebas. Comprueba que `"  p101  "` devuelve `"P101"`, que `"a"` devuelve `"A"` y que `""` y `"   "` lanzan `ValueError`.
3. Ejecuta el archivo de pruebas desde Unidad 8. El resultado esperado es `4 passed`. La función puede recibir cada línea del 172 como entrada y devolver un código normalizado.

```powershell
& "..\.venv\Scripts\python.exe" -m pytest -q .\test_transformaciones_175.py
```

## Preguntas de comprensión

1. ¿Por qué conviene probar una cadena de solo espacios además de la cadena vacía? ¿Qué error en tu función detectaría esa prueba?
2. Si `normalizar_codigo("")` devolviera `None`, ¿pasaría la prueba que usa `pytest.raises(ValueError)`? ¿Por qué?
