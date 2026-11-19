# Ejercicio 201. Registrar qué ocurrió en el pipeline

El pipeline ya combina dos fuentes, conserva el archivo anterior si una escritura falla y vuelve a procesar el lote. Ahora añadiremos un resumen de ejecución con `logging`: inicio, conteos, destino, duración y errores. Los registros ayudan a entender qué pasó sin imprimir todas las filas.

`logging`, `uuid` y `time` vienen con Python, así que no hace falta instalar nada.

## Ejemplo de registro con medidas

Guarda esto como `ejemplo_resumen_201.py` en Unidad 8:

```python
import logging
from time import perf_counter
from uuid import uuid4

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

ejecucion_id = uuid4()
inicio = perf_counter()
filas_cargadas = 12
segundos = perf_counter() - inicio

logging.info(
    "[%s] Filas cargadas: %s; duración: %.3f s",
    ejecucion_id,
    filas_cargadas,
    segundos,
)
```

`uuid4()` crea un identificador para agrupar mensajes de una misma ejecución. `perf_counter()` mide tiempo transcurrido. Los marcadores `%s` y `%.3f` se sustituyen por los valores que siguen; `%.3f` muestra tres decimales. `INFO` registra actividad normal. Si ocurre una falla, `ERROR` señala el problema.

## Tu práctica

Continúa en `198_pipeline.py`. Mantén el resumen devuelto por `ejecutar_pipeline()`. El bloque principal todavía tiene impresiones y una falla simulada del 200. Para dejar una corrida normal, quita de ese bloque las comprobaciones manuales `antes`, `despues` y `claves_unicas`. Conserva el parámetro `simular_fallo` en la función para poder probar el error temporalmente.

### Paso 1. Configura el registro

Importa `logging`, `perf_counter` desde `time` y `uuid4` desde `uuid`. Al inicio del bloque principal configura `logging.basicConfig()` con nivel `INFO` y formato que incluya fecha/hora, nivel y mensaje.

Crea un solo `ejecucion_id = uuid4()` para toda la corrida. Guarda el tiempo inicial con `perf_counter()` y registra el inicio con `logging.info()`.

### Paso 2. Registra y maneja el resultado

Llama a `ejecutar_pipeline(..., simular_fallo=False)` dentro de un `try`. Captura `OSError`, `ValueError` y `KeyError` en un `except`.

- Si falla, usa `logging.error()` para registrar el mismo `ejecucion_id` y el mensaje del error. Termina con `raise SystemExit(1)` para que PowerShell reciba un código distinto de cero.
- Si termina bien, calcula la duración restando el tiempo inicial al valor actual de `perf_counter()`. Usa `logging.info()` para registrar con el mismo ID de ejecución `filas_json`, `filas_csv`, `filas_cargadas`, `ruta_final` y duración.

Usa los valores del diccionario `resumen` que ya devuelve la función. No registres las filas completas; basta con conteos y la ruta.

### Paso 3. Revisa los registros

Ejecuta desde la carpeta `Aprendizaje` con el entorno virtual activo:

```powershell
py ".\Python\Unidad 8\198_pipeline.py"
```

La salida debe tener fecha y nivel `INFO`, un mismo identificador en los mensajes y los conteos 3, 2 y 5. La duración variará entre ejecuciones.

Para observar el registro de error, cambia temporalmente la llamada del pipeline a `simular_fallo=True` y ejecútalo otra vez. Debe aparecer un mensaje `ERROR` con el mismo identificador y el proceso debe terminar con código `1`. Luego vuelve a dejar `simular_fallo=False` para conservar la ejecución normal.

## Preguntas de comprensión

1. ¿Para qué sirve que todos los mensajes de una corrida compartan el mismo identificador?
2. ¿Por qué los conteos y la ruta suelen ser más útiles en el registro que imprimir todas las filas?
3. ¿Qué le indica a otro programa que el pipeline falló cuando termina con código `1`?
