# Ejercicio 203. Defensa del pipeline con un lote nuevo

Esta es la evaluación de cierre de la unidad 8. Vas a usar el pipeline del proyecto 5 con archivos nuevos, explicar por qué se elimina una fila duplicada y comprobar qué pasa cuando una cantidad del CSV no se puede convertir a entero.

Los archivos de entrada ya están en `203_datos/bruto/`. El pipeline original de 198 y su README deben permanecer sin cambios; harás una copia del programa para esta evaluación.

## Una revisión rápida: limpiar antes de comparar

Estas expresiones producen el mismo texto después de normalizar:

```python
primero = " A1 ".strip().upper()
segundo = "a1".strip().upper()
print(primero == segundo)
```

El resultado es `True`. Por eso dos filas distintas en su forma original pueden terminar con la misma clave después de quitar espacios y convertir a mayúsculas. La transformación del pipeline elimina duplicados exactos después de limpiar.

## Parte A. Ejecuta el lote nuevo

1. Copia `198_pipeline.py` como `203_pipeline_defensa.py` en Unidad 8. Conserva las funciones y los registros de ejecución.
2. En el bloque principal de la copia, cambia las rutas para usar:

```text
JSON:   203_datos/bruto/pedidos_api.json
CSV:    203_datos/bruto/ventas_sucursal.csv
Salida: 203_datos/procesado/filas.json
```

3. Ejecuta la copia desde PowerShell abierto en la carpeta `Aprendizaje`:

```powershell
py -S ".\Python\Unidad 8\203_pipeline_defensa.py"
```

4. Abre el archivo final y confirma los conteos del registro. El JSON produce tres filas antes de transformar; el CSV produce dos. Después de limpiar, quedan cuatro filas porque las dos líneas de producto A1 de P501 tienen la misma clave normalizada.

La salida debe conservar estos registros:

| origen | pedido_id | canal | producto_id | cantidad |
| --- | --- | --- | --- | ---: |
| api_pedidos | P501 | web | A1 | 2 |
| api_pedidos | P502 | web | B2 | 3 |
| archivo_sucursal | P601 | tienda | C3 | 4 |
| archivo_sucursal | P602 | web | D4 | 1 |

## Parte B. Analiza un dato inválido

El archivo `203_datos/bruto/ventas_sucursal_cantidad_invalida.csv` contiene `dos` en la columna `cantidad`. Para probarlo, en la copia temporal cambia `ruta_csv` a ese archivo y vuelve a ejecutar el pipeline.

El registro de error debe indicar que la cantidad no se pudo convertir. El proceso debe terminar con código `1`. Como el error ocurre al leer el CSV, antes de guardar, el archivo final válido de la Parte A debe conservar sus cuatro filas.

Después de la comprobación, deja `203_pipeline_defensa.py` apuntando al CSV válido.

## Defensa escrita

Contesta con tus palabras:

1. ¿Qué campos hicieron que las dos líneas de P501 se consideraran duplicadas después de normalizar?
2. ¿El pipeline guarda la fila inválida en un archivo de rechazados o detiene el lote completo? ¿Qué evidencia lo muestra?
3. ¿Por qué se conserva el resultado válido anterior si el CSV no se puede leer correctamente?
4. ¿Qué mejora implementarías para guardar los errores de una fila sin detener las demás? Menciona qué columnas incluirías en un registro de rechazo.
5. ¿Qué límites del proyecto explicarías en una entrevista para no presentar esta práctica como un sistema de producción?

La unidad queda cerrada cuando los conteos, el archivo final, el fallo y las explicaciones coincidan con lo observado.
