# Comprobaciones del proyecto 4

Revisión realizada el 2 de noviembre de 2026. El objetivo es dejar registrado qué se verificó para cerrar el proyecto y no confundir los resultados del caso principal con la cobertura de las pruebas.

## Pruebas del archivo del proyecto

Se ejecutó `test_analisis_papeleria.py` desde la carpeta del proyecto con Python 3.14.5 y las dependencias de Unidad 6. El resultado fue `Ran 3 tests` y `OK`.

| Test | Resultado esperado y comprobado |
| --- | --- |
| test_registros_periodo1 | Enero-junio: 107 aceptadas, 27 excluidas, 10 productos, 684 unidades e importe de $40,312.20. Los resúmenes y meses esperados coinciden. |
| test_registros_periodo2 | Periodo ampliado desde 2026-01-01 incluido hasta 2026-12-31 excluido: 108 aceptadas, 26 excluidas, 686 unidades e importe de $40,384.00. Incluye siete meses presentes. |
| test_registros_prueba3 | Misma línea con cantidad 2, precio 15 e importes 30 y 35: 0 aceptadas y 2 excluidas. Los datos de entrada son texto, igual que en los CSV. |

Los primeros dos tests comparan las tablas recibidas con copias anteriores y revisan las sumas de los resúmenes. También comprueban 134 capturas distintas mediante `fila_origen`. El detalle completo de identidad y conservación de campos se revisó adicionalmente.

## Comprobaciones complementarias

Estas comprobaciones se realizaron durante la revisión con tablas pequeñas en memoria y resultados esperados conocidos. No son métodos añadidos al archivo del alumno ni sustituyen sus tres pruebas. La tabla permite identificar los escenarios revisados y repetirlos cuando se amplíe la suite.

| Número | Caso revisado | Resultado |
| --- | --- | --- |
| 1 | Venta pequeña: 1 línea, 2 unidades, importe30, 1producto | OK |
| 2 | Fecha imposible | OK |
| 3 | Cantidad cero | OK |
| 4 | Cantidad negativa | OK |
| 5 | Cantidad fraccionaria | OK |
| 6 | Cantidad texto | OK |
| 7 | Precio cero | OK |
| 8 | Precio negativo | OK |
| 9 | Precio texto | OK |
| 10 | Precio tres decimales | OK |
| 11 | Importe texto | OK |
| 12 | Importe cero | OK |
| 13 | Importe incoherente | OK |
| 14 | Producto desconocido | OK |
| 15 | ID venta fraccionario | OK |
| 16 | Inicio incluido y fin excluido | OK |
| 17 | Copia exacta | OK |
| 18 | Conflicto importe | OK |
| 19 | Conflicto con fecha fuera periodo | OK |
| 20 | Categoría ausente conserva venta | OK |
| 21 | Catálogo clave repetida | OK |
| 22 | Catálogo nombre ausente | OK |
| 23 | Catálogo ID fraccionario | OK |
| 24 | Catálogo sin columna requerida | OK |
| 25 | Archivo con encabezados sin filas | OK |
| 26 | Periodo sin aceptadas | OK |
| 27 | Variación sin referencia y anterior cero | OK |

Para las capturas se comprobó la conservación de las entradas y que cada `fila_origen` apareciera una sola vez entre aceptadas y excluidas. En los casos de rechazo se comprobó que hubiera un motivo registrado. Los catálogos inválidos produjeron `ValueError`.

El caso del porcentaje con importe anterior igual a 0 es un ejemplo sintético de la función de resumen. No significa que la fuente principal contenga ventas válidas con importe 0.

## Conservación y conciliación del caso principal

Se compararon las seis columnas originales al reunir aceptadas y excluidas y ordenarlas por `fila_origen`. Coinciden con las 134 capturas de la fuente. Los identificadores de captura son exactamente 1 a 134, sin pérdidas, repeticiones ni sustituciones.

Se comprobaron los totales de 684 unidades y $40,312.20 en el detalle y en los tres resúmenes. Los importes se compararon con `rtol=0` y `atol=1e-8`, evitando confundir diferencias microscópicas de punto flotante con diferencias comerciales. Se comprobaron también enero sin variaciones y febrero con -$469.30 y aproximadamente -7.86%.

## Ejecución y exportaciones

Se preparó una carpeta temporal con el programa, los tests y copias de ambas fuentes. Se creó `salidas` y se ejecutó el programa para enero-junio utilizando el entorno de Unidad 6. En la revisión se utilizó un modo de gráficos sin ventanas para poder ejecutar todo el proceso.

Se generaron cinco CSV y tres PNG. Los CSV se leyeron nuevamente para comprobar cantidad de filas, identificadores y totales cuando corresponden; ninguno añadió una columna de índice. Los gráficos del proyecto se revisaron visualmente en sus entregas. Esta comprobación es de ejecución desde una carpeta limpia con el entorno existente; no es una prueba de instalación desde internet en un entorno vacío.

Los archivos fuente se mantuvieron sin cambios. Sus huellas SHA256 son:

| Archivo | SHA256 |
| --- | --- |
| catalogo_productos.csv | `7cd375e09284401d5552a39911edeaa63f4ac0fdbeb0ccd14beb56d9a74f13ec` |
| ventas_papeleria.csv | `cb17e54cb4caf178bf0db71e6f078348536ff3de096c640641bab6cfe9d91a2d` |

## Alcance de la aprobación

Se aprueba el caso de práctica de la Unidad 6 con sus resultados, tres tests, gráficos, explicaciones y verificaciones complementarias. No se afirma que el programa acepte cualquier formato de archivo ni que la suite cubra todos los errores posibles. Los avisos de pandas sobre `.values` en periodos no impidieron pasar las pruebas; se pueden atender al mantener el proyecto.

El código y los tests son la evidencia de programación del estudiante. La documentación final se redactó con apoyo de IA por solicitud expresa, a partir de resultados comprobados. Esta aprobación de la unidad no equivale a certificar preparación completa para un puesto de ciencia o ingeniería de datos; las siguientes unidades continúan esa formación.
