# Ejercicio 194. Procesar por lotes y medir recursos

Cuando un archivo es grande, cargar todos sus registros juntos puede ocupar mucha memoria. Procesar por lotes significa trabajar con un grupo, acumular su resultado y después continuar con el siguiente. En este ejercicio compararás los dos métodos con los mismos números.

## Herramientas de medición

`perf_counter()` mide el tiempo transcurrido. `tracemalloc` permite observar el pico de memoria asignada por Python durante un tramo. Ambos vienen con Python, así que no necesitas instalar paquetes.

Guarda este ejemplo como `ejemplo_medicion_194.py` en Unidad 8 y ejecútalo:

```python
from time import perf_counter
import tracemalloc

tracemalloc.start()
inicio = perf_counter()
datos = list(range(5000))
segundos = perf_counter() - inicio
memoria_actual, memoria_pico = tracemalloc.get_traced_memory()
tracemalloc.stop()

print("Registros:", len(datos))
print("Segundos:", round(segundos, 6))
print("Pico en KB:", round(memoria_pico / 1024, 2))
```

`start()` inicia la medición. `get_traced_memory()` devuelve la memoria actual y el pico desde que comenzó. Usaremos el pico. `stop()` detiene el seguimiento. El tiempo y la memoria pueden cambiar un poco entre ejecuciones; busca patrones, no una cifra idéntica. El pico de `tracemalloc` cubre memoria rastreada por Python, no toda la memoria del equipo.

## Tu práctica

Guarda el programa como `194_lotes_y_memoria.py` en Unidad 8. Harás la misma suma de dos maneras y compararás resultados, tiempo y pico de memoria.

### Paso 1. Crea dos funciones

Antes del bloque principal, define estas funciones:

1. `sumar_completo(total)`: crea una lista con los números desde `0` hasta `total - 1` usando `list(range(total))`, y devuelve su suma con `sum()`.
2. `sumar_por_lotes(total, tamano_lote)`: crea un acumulador con valor inicial `0`. Recorre los inicios de los lotes con `range(0, total, tamano_lote)`. En cada vuelta calcula el final con `min(inicio + tamano_lote, total)`, crea solo esa parte con `list(range(inicio, fin))` y suma el lote al acumulador. Al final devuelve el acumulador.

La primera función mantiene la lista completa mientras suma. La segunda conserva una lista pequeña por vuelta y guarda el total acumulado.

### Paso 2. Define los datos

En el bloque principal usa:

```python
total = 200_000
tamano_lote = 10_000
```

### Paso 3. Mide la función completa

Importa `perf_counter` y `tracemalloc` como en el ejemplo. Antes de llamar a `sumar_completo`, inicia `tracemalloc` y guarda el tiempo inicial con `perf_counter()`. Al volver de la función, calcula los segundos transcurridos y obtiene el pico con `get_traced_memory()`. Después detén `tracemalloc`.

Guarda el resultado de la suma, los segundos y el pico en variables distintas.

### Paso 4. Mide la función por lotes

Repite el mismo orden de medición para `sumar_por_lotes(total, tamano_lote)`. Usa nombres de variables distintos para conservar los dos resultados. Detén `tracemalloc` al terminar esta medición también.

### Paso 5. Compara

Imprime las dos sumas, los dos tiempos redondeados a seis decimales y los dos picos convertidos a KB con `pico / 1024`. Las sumas deben coincidir y valer `19_999_900_000`. El método por lotes debería mostrar un pico menor, aunque los tiempos pueden variar entre ejecuciones.

Ejecuta desde la carpeta `Aprendizaje` con el entorno virtual activo:

```powershell
py ".\Python\Unidad 8\194_lotes_y_memoria.py"
```

## Preguntas de comprensión

1. ¿Por qué las dos funciones deben devolver la misma suma aunque procesen los datos de forma distinta?
2. ¿Qué recurso esperas que disminuya al procesar por lotes y por qué?
3. Si el método por lotes tarda un poco más en esta ejecución, ¿eso demuestra que siempre será más lento?
