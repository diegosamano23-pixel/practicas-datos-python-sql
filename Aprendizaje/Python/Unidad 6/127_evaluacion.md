## Informe de ventas de ejercicio 127 - Datos de práctica.

## Objetivo y fuentes

El objetivo de la revisión es analizar y comparar las ventas de julio y agosto de 2026. Es necesario conocer la cantidad de pedidos distintos, las unidades vendidas y el importe total por mes y por categoría. También se deben separar las capturas aceptadas de las que se excluyen, conservando el motivo de cada exclusión.

Para realizar el análisis se utilizaron los siguientes archivos:

- `127_detalle_pedidos.csv`: contiene 17 capturas de líneas de productos vendidos. Una fila no representa necesariamente un pedido completo, ya que un mismo pedido puede contener varios productos.
- `127_catalogo_productos.csv`: contiene los identificadores, nombres y categorías de los cuatro productos del catálogo.
- `127_encargo_evaluacion.md`: contiene las reglas que se deben cumplir para aceptar los datos y realizar el reporte.

Los datos son ficticios y se utilizan únicamente para practicar. Los archivos originales se conservaron sin cambios; las conversiones y los cálculos se hicieron en columnas nuevas y sobre copias de las tablas.

El periodo solicitado empieza el 1 de julio de 2026 y termina antes del 1 de septiembre de 2026. Por lo tanto, se incluyen julio y agosto completos, pero no septiembre.

## Problemas y decisiones

1. El primer problema fue que la fecha se leyó como texto. Para resolverlo se convirtió a fecha con el formato `YYYY-MM-DD` y se guardó como `fecha_validada`. La fecha imposible se convirtió en un valor ausente y se excluyó por un problema de calidad, no por estar fuera del periodo.

2. Se encontraron cantidades que no cumplen con las reglas: una cantidad de 0 y otra de 1.5. En este ejercicio la cantidad debe ser un número entero mayor que 0. Se creó `cantidad_validada` y se excluyeron ambas capturas.

3. Se encontró un precio escrito como `error`. Se convirtió la columna a formato numérico y se guardó como `precio_unitario_validado`. Como ese texto no se puede convertir a número, la captura se excluyó por precio inválido. Además, la validación exige que los precios sean mayores que 0.

4. Se encontró el producto `X99`, que no existe dentro del catálogo. No se le asignó un nombre ni una categoría inventada; se dejó entre las capturas excluidas para poder revisar su referencia.

5. Se encontró una captura duplicada de la línea 202 del pedido 501. Las capturas 2 y 9 tienen los mismos datos de negocio. Se ordenaron por `captura_id` y se conservó la captura 2, por ser la de menor identificador. La captura 9 quedó registrada entre las excluidas.

6. Se encontró una captura válida del 1 de septiembre de 2026. Se excluyó por estar fuera del periodo solicitado. Esto no significa que sus datos sean incorrectos, solamente que no corresponden al reporte de julio y agosto.

No se eliminaron registros solamente por tener el mismo `pedido_id`, porque un pedido puede contener varias líneas de productos distintos. Para contar pedidos se utilizó la cantidad de identificadores distintos dentro de cada grupo.

Para agregar el nombre y la categoría se unió el detalle aceptado con el catálogo mediante `producto_id`. La relación es de muchas líneas a un producto. Antes de hacer la unión, el programa verifica que no existan identificadores de producto repetidos en el catálogo; si encuentra alguno, detiene el proceso con un error. Así se evita multiplicar las líneas al hacer esta unión.

El importe de cada línea se calculó multiplicando `cantidad_validada` por `precio_unitario_validado`. En el código y en el archivo aceptado esta columna se llama `importe`.

## Resultados y exclusiones

De las 17 capturas originales, se aceptaron 10 y se excluyeron 7. Las capturas excluidas fueron las siguientes:

| Captura | Motivo | Tipo de exclusión |
| --- | --- | --- |
| 9 | Repite la línea 202 del pedido 501. Se conservó la captura 2. | Calidad: duplicado |
| 12 | La cantidad es 0. | Calidad: cantidad inválida |
| 13 | La cantidad es 1.5, pero se requieren unidades enteras. | Calidad: cantidad inválida |
| 14 | La fecha es 2026-02-30, que no existe. | Calidad: fecha inválida |
| 15 | El producto X99 no aparece en el catálogo. | Calidad: referencia desconocida |
| 16 | El precio contiene el texto `error`. | Calidad: precio inválido |
| 17 | La fecha es 2026-09-01. | Fuera del periodo solicitado |

Las 10 líneas aceptadas corresponden a 8 pedidos distintos, con 23 unidades vendidas y un importe total de 620 unidades monetarias.

El resumen mensual quedó de la siguiente manera:

| Periodo | Pedidos distintos | Unidades vendidas | Importe total |
| --- | ---: | ---: | ---: |
| Julio de 2026 | 4 | 12 | 260.00 |
| Agosto de 2026 | 4 | 11 | 360.00 |

El resumen por mes y categoría quedó de la siguiente manera:

| Periodo | Categoría | Pedidos distintos | Unidades vendidas | Importe total |
| --- | --- | ---: | ---: | ---: |
| Julio de 2026 | LIMPIEZA | 1 | 3 | 60.00 |
| Julio de 2026 | PAPELERIA | 2 | 8 | 100.00 |
| Julio de 2026 | TECNOLOGIA | 1 | 1 | 100.00 |
| Agosto de 2026 | LIMPIEZA | 2 | 3 | 60.00 |
| Agosto de 2026 | PAPELERIA | 2 | 6 | 100.00 |
| Agosto de 2026 | TECNOLOGIA | 1 | 2 | 200.00 |

En agosto los pedidos por categoría suman 5, pero solamente hay 4 pedidos distintos en el mes. Esto sucede porque el pedido 505 contiene productos de PAPELERIA y LIMPIEZA: se cuenta una vez en cada categoría, pero solamente una vez en el total mensual. Por eso no se deben sumar los pedidos de las categorías para obtener el total del mes. Las unidades y los importes sí se pueden sumar.

Al haber pasado las condiciones, se obtuvieron los siguientes archivos:

- `127_lineas_aceptadas.csv`: contiene las 10 capturas aceptadas, sus datos originales, las columnas validadas, el nombre del producto, la categoría y el importe calculado.
- `127_lineas_excluidas.csv`: contiene las 7 capturas excluidas con su identificador y motivo.
- `127_resumen_mensual.csv`: contiene los pedidos distintos, unidades e importes de cada mes.
- `127_resumen_categoria.csv`: contiene las mismas métricas, separadas por mes y categoría.

Los cuatro archivos se exportaron sin añadir el índice de pandas.

## Gráfico

Se eligió un boxplot para representar el comportamiento de los importes por línea aceptada de julio y agosto juntos. La pregunta que responde es: ¿cómo se distribuyen los importes de las líneas incluidas y cuáles quedan separados de la mayor parte de los datos?

El gráfico utiliza los 10 importes individuales del archivo de aceptadas, no los totales por mes ni por categoría. Se guardó como `127_caja_importes_julio_agosto.png`, con título, fuente y unidades monetarias.

![Caja de importes por línea de julio y agosto de 2026](127_caja_importes_julio_agosto.png)

La mediana es 45. Esto representa el valor central al ordenar los importes. El primer cuartil es 32.50 y el tercero es 60, por lo que el rango intercuartílico, o IQR, es 27.50.

Con la regla de 1.5 veces el IQR, los límites calculados son -8.75 y 101.25. Los bigotes llegan a los valores observados de 20 y 100; no tienen que coincidir exactamente con esos límites. El importe de 200 queda separado como un valor atípico.

Ese importe corresponde a la captura 8 del pedido 506: se vendieron 2 memorias USB con precio unitario de 100. El dato cumple las validaciones, por lo tanto, se conserva. Que aparezca apartado en el gráfico no demuestra que sea un error.

Este boxplot muestra la distribución conjunta de ambos meses. No compara sus distribuciones por separado ni representa importes por pedido completo. La comparación mensual y por categoría se consulta en los resúmenes anteriores.

## Comprobaciones y límites.

Se hicieron condiciones para verificar que los archivos son correctos:

- Se verificó que `captura_id` no se repitiera entre aceptadas y excluidas. Pasó la condición.
- Se verificó que la cantidad de capturas originales fuera igual a las aceptadas más las excluidas: 17 = 10 + 7. Pasó la condición.
- Se verificó que no existieran líneas comerciales duplicadas dentro del archivo aceptado. Las 10 líneas tienen identificadores distintos. Pasó la condición.
- Se verificó que las unidades y los importes del detalle aceptado coincidieran con el resumen mensual. Pasó la condición.
- Se verificó que las unidades y los importes globales del resumen por categoría coincidieran con el mensual. Pasó la condición.
- Se verificaron también los importes y las unidades por mes entre el detalle y ambos resúmenes. Julio conserva 12 unidades y 260 de importe; agosto conserva 11 unidades y 360 de importe. Pasaron las condiciones.

En la revisión también se comprobó que cada captura original apareciera una sola vez entre las dos salidas, que los valores originales se conservaran y que los CSV guardados coincidieran con los resultados del código.

Al simular errores únicamente en memoria, los controles detectaron unidades trasladadas de un mes a otro y un cambio de importes en ambos resúmenes que conservaba el total global, pero no coincidía con el detalle por mes. En esos casos se detuvieron las exportaciones.

Resultados observados:

1. Julio y agosto tuvieron la misma cantidad de pedidos distintos: 4 por mes. Sin embargo, agosto tuvo una unidad menos vendida y un importe mayor.
2. El importe aumentó de 260 a 360, una diferencia de 100, equivalente a aproximadamente 38.46%. Esto describe los datos de práctica; no demuestra que las ventas de una empresa real estén creciendo.
3. TECNOLOGIA pasó de 100 a 200 de importe. PAPELERIA se mantuvo en 100 y LIMPIEZA en 60. Por lo tanto, en estos datos la diferencia de importe entre los meses está concentrada en TECNOLOGIA. Esto no explica por qué ocurrió el cambio.

Al trabajar con datos ficticios de solamente dos meses no se puede asegurar cómo se comportará una empresa real, ni establecer una tendencia o una causa para las diferencias. Tampoco se puede concluir que hubo más ganancias: no se incluyen costos, descuentos, impuestos, devoluciones ni envío.

Después de la variación del requisito, el programa solicita las fechas por teclado y la función de validación recibe los límites como argumentos. Sus comparaciones mensuales utilizan los valores en el orden de los grupos; para reutilizarlo con otros reportes o periodos se debe asegurar que los meses comparados sean los mismos y estén en el mismo orden.

Las referencias desconocidas y los datos inválidos se excluyen del cálculo, pero no se corrigen suponiendo valores. Sería necesario consultar la fuente antes de incorporar esas capturas en otro reporte.

## Variación del periodo y pruebas

Después de revisar el reporte original se solicitó incluir también septiembre de 2026. Para realizar el cambio, la función `validar_archivo` recibe `inicio` y `fin` como argumentos. Esos límites se utilizan tanto para seleccionar las filas aceptadas como para identificar las que están fuera del periodo. Se conserva el inicio incluido y el final excluido.

Se creó `test_variacion_127.py` con dos pruebas: una para conservar los resultados de julio-agosto y otra para comprobar el periodo ampliado. La variante se comprueba en memoria y no necesita reemplazar los CSV ni el gráfico del reporte original.

| Comprobación | Julio-agosto | Julio-septiembre |
| --- | ---: | ---: |
| Capturas aceptadas | 10 | 11 |
| Capturas excluidas | 7 | 6 |
| Pedidos distintos | 8 | 9 |
| Unidades vendidas | 23 | 24 |
| Importe total | 620.00 | 720.00 |

La captura 17, del 1 de septiembre, pasa de excluida por alcance a aceptada. No se corrigieron sus datos: ya cumplía las reglas de calidad. Al ampliar el periodo se incluye su pedido, con una unidad e importe de 100. Los valores de julio y agosto permanecen iguales.

Las pruebas verifican las cifras anteriores, los meses presentes y la ubicación de la captura 17. También comprueban que las 17 capturas originales se repartan sin pérdidas ni repeticiones: se revisan la cantidad de filas, los identificadores distintos y la igualdad de los identificadores completos ordenados. Además, se comparan las tablas con copias previas para verificar que la validación y el resumen no modifiquen las tablas recibidas.

En septiembre se comprobó una misma fila del resumen con 1 pedido distinto, 1 unidad e importe total de 100. Al ejecutar las dos pruebas, ambas pasaron y se obtuvo `OK`.

Para repetirlas desde `Unidad 6`, se utiliza:

```powershell
.\.venv\Scripts\python.exe -m unittest -v test_variacion_127.py
```

## Ejecución

Para ejecutar el archivo, la terminal debe estar ubicada en la carpeta `Unidad 6`. En su entorno virtual deben estar instaladas las bibliotecas pandas, NumPy y Matplotlib.

Se utiliza la siguiente línea en la ventana de comandos:

```powershell
.\.venv\Scripts\python.exe .\evaluacion_ventas_127.py
```

Es necesario utilizar el Python de ese entorno, porque las bibliotecas de otro Python instalado en la computadora pueden ser diferentes. El programa solicita la fecha de inicio y la fecha final. Para reproducir los resultados y el gráfico de julio-agosto documentados en este informe, se ingresa `2026-07-01` como inicio y `2026-09-01` como final.

Al ejecutar el programa se comprueban los datos, se generan los cuatro CSV y el gráfico, y se muestra la ventana del boxplot. Los archivos de salida conservan sus nombres: ejecutar otro periodo sobre esos mismos nombres reemplaza sus resultados. Para verificar la ampliación sin cambiar las exportaciones originales se utilizan las pruebas descritas arriba.
