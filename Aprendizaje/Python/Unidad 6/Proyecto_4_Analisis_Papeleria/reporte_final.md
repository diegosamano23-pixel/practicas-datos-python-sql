## Informe de ventas de papelería del proyecto 4 - Datos de práctica

## Objetivo y fuentes

El objetivo de la revisión es analizar las ventas de una papelería durante enero a junio de 2026. Es necesario conocer los productos con más unidades vendidas, las categorías que generan mayor importe y los cambios del importe entre los meses. También se deben separar las capturas aceptadas de las que se excluyen, conservando sus datos originales y el motivo de la exclusión.

Para realizar el análisis se utilizaron los siguientes archivos:

- `datos/ventas_papeleria.csv`: contiene 134 capturas y seis columnas originales.
- `datos/catalogo_productos.csv`: contiene los identificadores, nombres y categorías de 10 productos.
- `REQUISITOS.md`: contiene las reglas que se deben cumplir para aceptar las ventas y realizar los reportes.

Los datos son ficticios y se utilizan únicamente para practicar. No representan las ventas de una empresa real. El periodo empieza el 1 de enero de 2026 y termina antes del 1 de julio de 2026; por lo tanto, se incluyen enero a junio completos, pero no julio.

Cada `venta_id` identifica una línea comercial de un producto. Una línea puede tener varias unidades de ese producto. Este archivo no contiene un identificador de ticket o pedido completo, por lo que no se contaron las líneas como si fueran pedidos.

## Problemas y decisiones

1. El primer problema fue que las fechas, cantidades, precios e importes se leyeron como texto. Para resolverlo se crearon columnas de trabajo para convertir sus valores. Los textos que no se pudieron convertir quedaron como ausentes y se excluyeron cuando el campo era obligatorio. Los campos originales se conservaron.

2. Se encontraron categorías escritas de distintas formas, ya sea por mayúsculas, minúsculas o espacios al inicio y al final. Se creó `categoria_limpia`, quitando los espacios extremos y pasando el texto a mayúsculas. Para la Bolsa de regalo faltaba la categoría; se utilizó `SIN CATEGORIA` en la columna de trabajo, conservando el dato original ausente. Esto permite incluir sus ventas sin inventar una categoría real.

3. Se encontraron capturas duplicadas. Si todos sus datos de negocio eran iguales, se conservó una copia y la otra quedó excluida. Si el mismo `venta_id` tenía datos distintos, se excluyeron las capturas en conflicto hasta contar con evidencia. Se hizo esta revisión antes de filtrar por fechas, porque una captura fuera del periodo puede contradecir a otra que sí está dentro.

4. Se validó que las cantidades fueran enteras mayores que 0 y que los precios e importes fueran numéricos y positivos. Los identificadores también deben ser enteros positivos. Los precios deben tener hasta dos decimales y el importe original debe coincidir con cantidad por precio unitario.

5. Para no confundir diferencias pequeñas de punto flotante con un error de la venta, las comparaciones de importes utilizan `rtol=0` y `atol=1e-8`. El importe de cada línea se calcula y redondea a dos decimales en `importe_calculado`. Los resúmenes suman esa misma columna. `importe_validado` contiene la conversión numérica del importe recibido, no reemplaza al original.

6. Se encontraron productos que no existen en el catálogo. Esas capturas quedaron excluidas; no se les asignó un nombre ni una categoría inventada. Antes de unir las tablas se comprobó que el catálogo tuviera las columnas necesarias, nombres válidos e identificadores enteros positivos, sin claves repetidas.

Para rastrear cada captura se agregó `fila_origen` desde 1 hasta 134. No reemplaza a `venta_id`: permite comprobar que cada fila recibida quede una sola vez entre aceptadas y excluidas, aunque una línea comercial aparezca repetida.

## Resultados y exclusiones

De las 134 capturas originales se aceptaron 107 y se excluyeron 27. Se conservaron 684 unidades vendidas, correspondientes a 10 productos distintos, con un importe total de **$40,312.20 MXN**.

Las exclusiones quedaron de la siguiente manera, según el motivo registrado en el archivo exportado:

| Motivo | Capturas |
| --- | ---: |
| Cantidad inválida | 5 |
| Identificador de venta repetido con datos distintos | 4 |
| Fecha ausente o no válida | 3 |
| Producto sin referencia en el catálogo | 3 |
| Copia exacta de otra captura | 3 |
| Fecha fuera del periodo | 2 |
| Precio inválido | 2 |
| Importe original incoherente | 1 |
| Precio con más de dos decimales | 1 |
| Identificador de venta inválido | 1 |
| Importe original inválido | 1 |
| Identificador de venta ausente | 1 |

En total son 25 capturas excluidas por calidad y 2 por estar fuera del periodo. Estar fuera del periodo no significa que los datos estén mal. Los motivos se guardan como texto en `motivo_exclusion`, incluyendo la distinción entre calidad y alcance; no existe una columna independiente de tipo de exclusión.

El resumen mensual quedó de la siguiente manera:

| Periodo | Líneas aceptadas | Unidades | Importe MXN | Variación MXN | Variación porcentual |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-01 | 18 | 111 | 5,973.60 | No aplica | No aplica |
| 2026-02 | 17 | 105 | 5,504.30 | -469.30 | -7.86% |
| 2026-03 | 18 | 123 | 7,832.00 | 2,327.70 | 42.29% |
| 2026-04 | 18 | 117 | 7,196.50 | -635.50 | -8.11% |
| 2026-05 | 18 | 111 | 6,540.00 | -656.50 | -9.12% |
| 2026-06 | 18 | 117 | 7,265.80 | 725.80 | 11.10% |

El primer mes no tiene una variación calculada porque no existe un mes anterior dentro del resumen. Tampoco se asigna un porcentaje cuando el importe anterior es 0. Si falta un mes, primero se debe revisar la cobertura; no se puede completar con 0 solamente porque no aparece.

## Hallazgos y gráficos

### 1. Productos con más unidades vendidas

El Mouse inalámbrico fue el producto con más unidades vendidas: 98. Le siguieron la Carpeta tamaño carta con 96 y el Borrador con 92. Esto responde a la cantidad de piezas vendidas, no a la cantidad de tickets ni a la ganancia que deja cada producto.

![Unidades vendidas por producto](salidas/unidades_por_producto.png)

### 2. Categorías con mayor importe

TECNOLOGIA generó $29,669.00, que representan aproximadamente 73.60% del importe aceptado. PAPELERIA tuvo $6,578.80 y LIMPIEZA $3,420.00. Se conservaron $644.40 en `SIN CATEGORIA`; esos importes no se eliminaron por faltar la clasificación.

La suma de las cuatro categorías es $40,312.20, el mismo importe del detalle y del resumen mensual. Que TECNOLOGIA tenga mayor importe no demuestra que sea la categoría más rentable, porque no se cuenta con los costos de los productos.

![Importe total por categoría](salidas/importe_por_categoria.png)

### 3. Cambios entre los meses

Marzo tuvo el mayor importe del periodo, con $7,832.00. Frente a febrero aumentó $2,327.70, equivalentes a aproximadamente 42.29%. Después se observaron disminuciones en abril y mayo, y en junio el importe aumentó $725.80 frente a mayo, aproximadamente 11.10%.

Estos cambios describen los registros aceptados. No se puede asegurar que ocurrieron por promociones, cambios de demanda o alguna otra causa solamente con estos datos.

![Importe vendido por mes](salidas/importe_mensual.png)

## Comprobaciones

Se hicieron condiciones para verificar que los resultados son correctos:

- Se comprobó la partición de capturas: 134 = 107 aceptadas + 27 excluidas. Cada `fila_origen` aparece una sola vez y se conservaron los valores de las seis columnas originales.
- Se comprobó que no quedaran líneas comerciales repetidas entre las aceptadas y que la unión con el catálogo no multiplicara los resultados.
- Se comprobó que las unidades y los importes del detalle coincidieran con los resúmenes por producto, mes y categoría, tanto globalmente como por mes cuando corresponde.
- Se ejecutaron los tres tests de `test_analisis_papeleria.py`. Pasaron el periodo inicial, el periodo ampliado y el conflicto de una misma línea con importes de 30 y 35.
- En la revisión complementaria se probaron 27 casos pequeños, incluyendo fechas límite, datos inválidos, copias, conflictos, categoría ausente, catálogo inválido, archivo sin filas y porcentaje con importe anterior igual a 0. Esas comprobaciones están descritas en `COMPROBACIONES.md`; son adicionales a los tres tests del archivo del proyecto.
- Se ejecutó el programa desde una copia limpia de la carpeta utilizando el entorno comprobado. Se generaron cinco CSV sin índice añadido y tres gráficos, y se revisaron las exportaciones mediante su lectura posterior.

## Recomendaciones y límites

1. Conviene revisar el surtido y la disponibilidad de los productos con más unidades vendidas, empezando por Mouse inalámbrico, Carpeta tamaño carta y Borrador. Para decidir cuánto comprar harían falta existencias, tiempos de entrega y datos de proveedores; estos resultados no dan una cantidad exacta de compra.

2. Conviene revisar las 27 capturas excluidas y completar la categoría de Bolsa de regalo consultando la fuente. Los conflictos no deben resolverse escogiendo el importe más alto ni la captura que entre en el periodo. Al contar con evidencia se podrá corregir la fuente de trabajo y volver a generar el reporte, conservando el registro original.

Al trabajar con datos ficticios de seis meses no se puede afirmar cómo se comportará una empresa real. Los resultados solamente describen las líneas aceptadas; las capturas excluidas pueden limitar la interpretación. No se incluyen costos, descuentos, devoluciones, impuestos ni envío, por lo que no se calculó utilidad ni rentabilidad y tampoco se hicieron pronósticos.

El código compara cada mes disponible con la fila anterior del resumen. En esta entrega están los seis meses consecutivos; si se trabaja con fuentes que tengan meses ausentes, hay que revisar esa continuidad antes de llamar al resultado una variación respecto al mes anterior.

## Ejecución

Desde la carpeta del proyecto, utilizando el entorno de Unidad 6:

```powershell
..\.venv\Scripts\python.exe .\analisis_papeleria.py
```

Se ingresa `2026-01-01` como inicio y `2026-07-01` como final. Para repetir las pruebas:

```powershell
..\.venv\Scripts\python.exe -m unittest -v test_analisis_papeleria.py
```

El README contiene la instalación, las dependencias y el significado de cada salida. Ejecutar otro periodo con los mismos nombres reemplaza los CSV y gráficos anteriores.
