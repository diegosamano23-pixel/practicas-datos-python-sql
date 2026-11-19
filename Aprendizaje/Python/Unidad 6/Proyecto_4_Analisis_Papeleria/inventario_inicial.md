# Inventario de las fuentes de papelería

Este inventario se documentó el 2 de noviembre de 2026 a partir de las fuentes originales conservadas. Describe cómo se leen antes de la limpieza; se completa al cierre y no se presenta como un archivo escrito antes de programar.

## Fuentes y dimensiones

| Fuente | Filas de datos | Columnas originales |
| --- | ---: | ---: |
| datos/ventas_papeleria.csv | 134 | 6 |
| datos/catalogo_productos.csv | 10 | 3 |

Se utiliza `pd.read_csv(..., dtype=str)` para conservar los valores originales como texto. Los campos vacíos se detectan como ausentes; el texto `error` no es un ausente hasta intentar la conversión correspondiente. `fila_origen` se agrega en memoria y no forma parte del CSV original.

## Campos y ausentes antes de validar

| Fuente | Campo | Tipo leído | Ausentes |
| --- | --- | --- | ---: |
| Ventas | venta_id | Texto | 1 |
| Ventas | fecha | Texto | 1 |
| Ventas | producto_id | Texto | 1 |
| Ventas | cantidad | Texto | 1 |
| Ventas | precio_unitario | Texto | 0 |
| Ventas | importe | Texto | 0 |
| Catálogo | producto_id | Texto | 0 |
| Catálogo | nombre_producto | Texto | 0 |
| Catálogo | categoria | Texto | 1 |

Que un campo tenga cero ausentes no demuestra que todos sus valores sean válidos. Es necesario convertir y aplicar las reglas del diseño.

## Observaciones

1. Las cantidades, precios e importes se leen como texto. Se deben convertir en columnas de trabajo antes de realizar operaciones, conservando los originales.
2. Hay identificadores repetidos en las capturas. Se deben distinguir las copias exactas de los conflictos; no se puede eliminar una fila solamente por repetir el identificador sin revisar sus campos.
3. Las categorías presentan diferencias de escritura y una ausencia. Se debe normalizar su presentación y conservar las ventas de productos con categoría ausente mediante una etiqueta derivada.
4. Hay capturas con fechas fuera del periodo inicial y otras con fechas no válidas. Estar fuera del reporte y tener una fecha inválida son motivos distintos.
5. El importe recibido necesita validación además del cálculo de cantidad por precio. No se puede reemplazar silenciosamente un importe incoherente.

El [informe final](reporte_final.md) describe las decisiones aplicadas y sus resultados. Las fuentes son ficticias y permanecieron sin cambios.
