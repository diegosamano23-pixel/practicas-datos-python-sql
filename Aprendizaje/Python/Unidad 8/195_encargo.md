# Ejercicio 195. Evitar publicar una carga parcial

Una carga es **atómica** cuando se aplica completa o no cambia el destino. Si el primer registro es válido y el siguiente no, no queremos dejar guardado solo el primero. En Python puedes preparar los cambios en una copia temporal y devolverla únicamente si todo el lote termina bien. En una base de datos, una transacción cumple un propósito similar mediante `COMMIT` y `ROLLBACK`.

## Ejemplo de preparación temporal y error

Guarda esto como `ejemplo_atomicidad_195.py` en Unidad 8 y ejecútalo. No requiere instalaciones.

```python
def aplicar_cambios(agenda, lote):
    trabajo = agenda.copy()
    for codigo in lote:
        if lote[codigo] < 0:
            raise ValueError("No se aceptan valores negativos")
        trabajo[codigo] = lote[codigo]
    return trabajo


agenda = {"A": 12}
lote = {"B": 8, "C": -2}

try:
    agenda = aplicar_cambios(agenda, lote)
except ValueError as error:
    print("No se aplicó el lote:", error)

print(agenda)
```

La copia `trabajo` recibe los cambios temporales. Al llegar al valor negativo, `raise` interrumpe la función antes de `return`. Por eso la asignación a `agenda` no se completa y el diccionario original sigue igual. `except` captura el error para mostrarlo. [Python, excepciones](https://docs.python.org/3.14/tutorial/errors.html).

## Tu práctica

Guarda el programa como `195_atomicidad.py` en Unidad 8.

### Paso 1. Crea la función

Antes del bloque principal, define `cargar_atomico(destino, lote)`. Sigue el patrón del ejemplo:

1. Haz una copia de `destino` y llámala `trabajo`.
2. Recorre las claves de `lote`.
3. Si la cantidad asociada a una clave es menor que cero, lanza `ValueError` con un mensaje claro.
4. Si es válida, guarda esa clave y cantidad en `trabajo`.
5. Después del ciclo, devuelve `trabajo`.

La función no debe modificar directamente `destino` mientras recorre el lote.

### Paso 2. Prepara el caso de fallo

En el bloque principal, usa estos datos:

```python
destino = {"P401": 100, "P402": 80}
lote = {"P402": 95, "P403": 40, "P404": -1}
destino_antes = destino.copy()
```

El lote actualiza P402 y agrega P403, pero P404 tiene una cantidad inválida. Llama a la función dentro de `try` y asigna el resultado de regreso a `destino`. En `except ValueError as error`, imprime un mensaje que incluya el error.

### Paso 3. Comprueba el estado

Después del `try/except`, imprime `destino` y compara `destino == destino_antes`. Como el lote falló, debes obtener solamente P401 con 100 y P402 con 80, y la comparación debe dar `True`. P403 no debe quedar publicado parcialmente.

### Paso 4. Comprueba el caso exitoso

Crea un segundo lote válido con P402 en 95, P403 en 40 y P404 en 1. Vuelve a llamar la función y asigna el resultado a `destino`. Ahora debe quedar P401, P402, P403 y P404 con las cantidades indicadas.

Ejecuta desde la carpeta `Aprendizaje` con el entorno virtual activo:

```powershell
py ".\Python\Unidad 8\195_atomicidad.py"
```

## Preguntas de comprensión

1. ¿Por qué P403 no se agrega al destino cuando P404 provoca el error?
2. ¿Qué cambia en la segunda llamada cuando todas las cantidades son válidas?
3. ¿Por qué este ejemplo sirve para entender una transacción, pero no reemplaza una transacción real de PostgreSQL?
