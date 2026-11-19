# Ejercicio 199. Integrar una fuente CSV

El pipeline actual extrae pedidos de un JSON. En este paso añadiremos un CSV de otra fuente. Para poder analizar ambas entradas juntas, cada fila debe tener las mismas columnas y conservar su procedencia, es decir, el nombre de la fuente de donde salió.

El archivo de práctica ya está preparado en `199_datos/bruto/ventas_sucursal.csv`. Sus dos pedidos representan datos de una sucursal. No necesitas descargar ni instalar nada.

## Antes de integrar el archivo

El módulo `csv` viene incluido con Python. `csv.DictReader` toma los encabezados como claves y cada fila como un diccionario. Los valores se leen como texto, aunque representen números.

```python
import csv

with open("ventas.csv", "r", newline="", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        print(fila["producto"], int(fila["cantidad"]))
```

`newline=""` permite que el módulo maneje correctamente los finales de línea. `int()` convierte una cantidad como `"3"` en el entero `3`. La fila contiene los encabezados como claves, por ejemplo `fila["producto"]`.

## Tu práctica

Continúa trabajando en `198_pipeline.py`; este ejercicio amplía el mismo proyecto. La entrada existente es el JSON de `188_datos` y la nueva entrada es el CSV de `199_datos`.

### Paso 1. Crea una función para leer el CSV

Importa `csv` y define `leer_ventas_csv(ruta_csv)` antes de `ejecutar_pipeline()`.

1. Crea una lista vacía para las filas.
2. Abre `ruta_csv` con modo lectura, `newline=""` y `encoding="utf-8"`.
3. Crea `csv.DictReader(archivo)` y recorre sus filas.
4. Para cada fila crea un diccionario con estas cinco columnas: `origen`, `pedido_id`, `canal`, `producto_id` y `cantidad`.
5. Pon `"archivo_sucursal"` como origen. Copia los tres textos de pedido, canal y producto. Convierte cantidad con `int()`.
6. Agrega cada diccionario a la lista y devuelve la lista después de cerrar el archivo.

### Paso 2. Añade el CSV a la orquestación

Modifica `ejecutar_pipeline()` para recibir también `ruta_csv`. Conserva el flujo del 198 para leer y aplanar el JSON. Después llama a `leer_ventas_csv(ruta_csv)` y concatena las filas del JSON y del CSV en una lista. Pasa esa lista combinada a `transformar_filas()` y continúa guardando y verificando el JSON final.

No unas ambas listas antes de aplanar el JSON: la función de aplanado necesita el documento JSON anidado, mientras que el CSV ya contiene una fila por pedido.

### Paso 3. Prepara la ruta y ejecuta

En el bloque principal, construye esta ruta junto a las rutas que ya tienes:

```text
199_datos/bruto/ventas_sucursal.csv
```

Pásala a `ejecutar_pipeline()` junto con la ruta JSON y la ruta final. Guarda el resultado combinado en:

```text
199_datos/procesado/fecha=2026-11-11/filas.json
```

Ejecuta desde la carpeta `Aprendizaje` con el entorno virtual activo:

```powershell
py ".\Python\Unidad 8\198_pipeline.py"
```

### Resultado esperado

El archivo final debe contener cinco filas: tres con `origen` igual a `api_pedidos` y dos con `origen` igual a `archivo_sucursal`. Las cantidades deben ser enteros, no textos. El conteo debe mostrar tres filas del JSON, dos del CSV y cinco filas procesadas en total.

## Preguntas de comprensión

1. ¿Por qué agregamos `origen` a las filas de la sucursal?
2. ¿Por qué convertimos `cantidad` a entero al leer el CSV?
3. ¿Por qué el JSON necesita aplanarse antes de combinarse con el CSV?
