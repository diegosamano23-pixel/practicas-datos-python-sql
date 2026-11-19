# Ejercicio 185. Transformación determinista

Una transformación es **determinista** si, con la misma entrada, devuelve la misma salida. Es **idempotente** si aplicar la transformación otra vez a su propia salida produce los mismos datos. Son dos comprobaciones distintas. En un pipeline puedes volver a ejecutar una limpieza y comprobar si sus resultados se mantienen.

## Ejemplo

Guarda esto como `ejemplo_determinista_185.py` en Unidad 8. Usa Python básico.

```python
def limpiar_ciudad(registro):
    limpio = registro.copy()
    ciudad = limpio.get("ciudad")
    limpio["ciudad"] = (ciudad or "").strip().lower() or "sin_ciudad"
    return limpio


original = {"cliente": "Ana", "ciudad": "  Culiacán  "}
limpio = limpiar_ciudad(original)
print(repr(original["ciudad"]))
print(limpio["ciudad"])
print(limpiar_ciudad(limpio) == limpio)
```

`copy()` crea un diccionario que puedes modificar sin cambiar el original. `get("ciudad")` devuelve `None` si falta la clave. En `(ciudad or "")`, la cadena vacía permite llamar a `strip()` cuando el valor es `None`. Después de limpiar, `or "sin_ciudad"` proporciona el valor por defecto si el resultado quedó vacío. Las salidas son `'  Culiacán  '`, `culiacán` y `True`.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_determinista_185.py
```

## Tu práctica

1. Crea `185_transformacion_determinista.py` con `transformar_filas(filas)`. Recibe una lista de filas aplanadas con campos de texto y cantidades enteras válidas. El canal puede faltar, ser `None` o ser texto. Devuelve una lista de filas nuevas y conserva el orden de primera aparición.
2. Copia cada fila antes de limpiarla. Usa `.strip().lower()` en `origen`, `.strip().upper()` en `pedido_id` y `producto_id`, y conserva `cantidad`. Para `canal`, usa `sin_canal` cuando falte, sea `None` o quede vacío al quitar espacios. Para los demás canales usa minúsculas y quita espacios de los extremos.
3. Después de limpiar, compara los cinco campos. Elimina un duplicado solo cuando los cinco valores coinciden. Puedes construir una tupla con los cinco valores y usar el conjunto de elementos vistos del 179. Conserva la primera aparición de cada combinación. Dos filas con cantidades distintas se conservan.
4. Prueba con estas seis filas.

```python
filas = [
    {"origen": " API_PEDIDOS ", "pedido_id": " p101 ", "canal": " WEB ", "producto_id": " a1 ", "cantidad": 2},
    {"origen": "api_pedidos", "pedido_id": "P101", "canal": "web", "producto_id": "A1", "cantidad": 2},
    {"origen": "api_pedidos", "pedido_id": "P101", "canal": None, "producto_id": "B2", "cantidad": 1},
    {"origen": "api_pedidos", "pedido_id": "P102", "producto_id": "C3", "cantidad": 4},
    {"origen": "api_pedidos", "pedido_id": "P101", "canal": "web", "producto_id": "A1", "cantidad": 3},
    {"origen": "api_pedidos", "pedido_id": "P101", "canal": "   ", "producto_id": "B2", "cantidad": 1},
]
```

Deben quedar estas cuatro filas, todas con `origen = "api_pedidos"`.

| pedido_id | canal | producto_id | cantidad |
| --- | --- | --- | --- |
| P101 | web | A1 | 2 |
| P101 | sin_canal | B2 | 1 |
| P102 | sin_canal | C3 | 4 |
| P101 | web | A1 | 3 |

5. Guarda una copia de la entrada con `original = [fila.copy() for fila in filas]`. Calcula `limpias = transformar_filas(filas)`. Comprueba que `filas == original`, que `transformar_filas(filas) == limpias` y que `transformar_filas(limpias) == limpias`. La segunda comparación verifica la misma entrada. La tercera verifica la idempotencia.

```powershell
& "..\.venv\Scripts\python.exe" .\185_transformacion_determinista.py
```

## Preguntas de comprensión

1. ¿Por qué se construye la clave de duplicados después de limpiar los campos?
2. Si la primera ejecución devuelve cuatro filas y limpiar esas cuatro devuelve tres, ¿qué propiedad falla?
