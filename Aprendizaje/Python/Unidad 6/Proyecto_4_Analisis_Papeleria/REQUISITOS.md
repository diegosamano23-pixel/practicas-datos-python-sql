## TEMA: ANÁLISIS DE VENTAS DE UNA PAPELERÍA

Diseño aprobado el 31 de octubre de 2026. Implementación y resultados comprobados al cierre del 2 de noviembre de 2026. El informe final y COMPROBACIONES.md registran los resultados y el alcance de la revisión; este archivo conserva las reglas del proyecto.

## 1. USUARIO Y OBJETIVO

El usuario será el dueño o algún gerente de turno de la papelería. Utilizará los reportes para conocer cómo van las ventas durante un periodo y decidir qué productos o categorías conviene revisar para priorizar su promoción o el análisis del surtido.

El usuario podrá seleccionar el inicio y el fin del periodo. Esa selección permite consultar el reporte; la decisión de negocio se apoya en los productos más vendidos, los importes por categoría y los cambios entre meses. No se determinarán cantidades exactas de compra, porque no se proponen datos de existencias ni de proveedores.

## 2. PREGUNTAS DEL NEGOCIO Y ALCANCE

### Preguntas

1. ¿Cuáles son los productos con más unidades vendidas durante el periodo analizado?
2. ¿Qué categorías generan el mayor importe de ventas durante ese periodo?
3. ¿Cómo cambia el importe vendido de un mes a otro, tanto en cantidad monetaria como en porcentaje cuando sea posible calcularlo?

Se utiliza “unidades vendidas” en la primera pregunta para que “mayores ventas” no se confunda con mayor importe. Los cambios entre meses serán descriptivos; no se afirmará que existe una diferencia estadísticamente significativa.

### Alcance

Se propone trabajar con datos ficticios de enero a junio de 2026. El periodo inicial será desde `2026-01-01` incluido hasta `2026-07-01` excluido. El programa permitirá consultar otros intervalos dentro de la cobertura de las fuentes, conservando inicio incluido y fin excluido. El inicio debe ser anterior al fin y ambos deben ser fechas válidas.

Incluye:

- Líneas de ventas válidas correspondientes al periodo seleccionado.
- Análisis por producto, categoría y mes.
- Unidades vendidas e importes en pesos mexicanos (MXN), con presentación de importes a dos decimales.
- Conservación de los datos originales, separación de capturas aceptadas y excluidas, y registro de motivos.
- Comparación de unidades e importes entre el detalle y los resúmenes.

No incluye:

- Pronóstico de ventas ni explicaciones de causa a partir de una comparación de meses.
- Información de proveedores, existencias o costos operativos.
- Cálculo de utilidad o rentabilidad.
- Devoluciones, descuentos, impuestos ni envío. El importe de la línea corresponde a cantidad por precio unitario.

Si faltan registros de un mes, se revisará la cobertura de la fuente antes de afirmar que hubo cero ventas. La ausencia de filas por sí sola no demuestra que el mes esté completo.

## 3. FUENTES PROPUESTAS

Se utilizarán dos archivos CSV nuevos con datos ficticios, identificados como tales en el README. No son registros de una empresa real ni una copia renombrada de las fuentes del ejercicio 127. La cobertura de fechas y el significado de los campos se documentarán al preparar los archivos.

1. `datos/ventas_papeleria.csv`: contiene las capturas de líneas de venta, con `venta_id`, `fecha`, `producto_id`, `cantidad`, `precio_unitario` e `importe`.
2. `datos/catalogo_productos.csv`: contiene `producto_id`, `nombre_producto` y `categoria`.

El precio del análisis se toma de la línea vendida. El catálogo sirve para agregar nombre y categoría; no se utilizará para reemplazar un precio histórico de la venta.

## 4. ESTRUCTURA

### Tabla de ventas

Cada fila recibida representa una captura de una línea de venta de un producto. `venta_id` identifica esa línea comercial y debe quedar una sola vez entre las aceptadas. Si se repite, se debe revisar si es una copia exacta o si contiene datos en conflicto.

Este modelo no tiene un identificador de ticket o pedido completo. Por lo tanto, no se contará `venta_id` como si representara un ticket con varios productos. Las métricas propuestas se basan en líneas, productos, unidades e importes.

Al cargar el archivo se añadirá `fila_origen`, un número consecutivo desde 1 para cada fila de datos, sin contar el encabezado. Este campo no reemplaza `venta_id`: permite rastrear cada captura, incluso cuando se repite una línea comercial. El archivo fuente no se modifica.

### Tabla de productos y unión

Cada fila representa un producto del catálogo y `producto_id` es su clave única. Un mismo producto puede aparecer en muchas líneas de venta.

Se propone una unión izquierda del detalle con el catálogo mediante `producto_id`, con relación muchas a una. Antes de unir se verificará que la clave del catálogo no esté repetida. Si se encuentra repetida, se detendrá el análisis hasta revisar la fuente, porque la unión podría multiplicar filas e importes.

Las líneas cuyo producto no exista en el catálogo se registrarán como excluidas por referencia desconocida. La unión de las líneas válidas debe conservar su cantidad de filas y su importe total.

## 5. DICCIONARIO DE DATOS

### Tabla de ventas

Los tipos indicados son los esperados después de validar. Los campos originales se conservan y las conversiones se guardan en columnas de trabajo.

| Campo | Tipo esperado | Significado | Unidad | Nulos | Regla de validación |
| --- | --- | --- | --- | --- | --- |
| venta_id | Entero | Identificador de línea comercial | No aplica | No | Entero positivo; una ocurrencia final por línea. Los repetidos se revisan según las reglas de duplicados. |
| fecha | Fecha | Fecha de la línea de venta | No aplica | No | Fecha existente con formato YYYY-MM-DD. El periodo se revisa por separado. |
| producto_id | Entero | Identificador del producto vendido | No aplica | No | Entero positivo que exista en el catálogo. |
| cantidad | Entero | Unidades vendidas en la línea | Piezas | No | Valor numérico, entero y mayor que 0. |
| precio_unitario | Decimal | Precio de una unidad al realizar la venta | MXN por pieza | No | Valor numérico mayor que 0, con hasta dos decimales. |
| importe | Decimal | Total de la línea registrado en la fuente | MXN | No | Valor numérico positivo que coincida, a dos decimales, con cantidad por precio unitario. |

Se crean `fecha_validada`, `cantidad_validada`, `precio_unitario_validado`, `venta_id_validada`, `producto_id_validado` e `importe_validado` para convertir los campos originales sin reemplazarlos. `importe_validado` contiene el importe recibido convertido a número. `importe_calculado` se calcula con la cantidad y el precio validados, redondeando cada línea a dos decimales. Los resúmenes suman `importe_calculado` para conservar la conciliación.

Si el importe original no coincide con el cálculo, la captura quedará excluida por inconsistencia hasta contar con evidencia para corregirla. No se reemplazará silenciosamente el importe original.

### Tabla de productos

| Campo | Tipo esperado | Significado | Unidad | Nulos | Regla de validación |
| --- | --- | --- | --- | --- | --- |
| producto_id | Entero | Identificador del producto en el catálogo | No aplica | No | Entero positivo y único. |
| nombre_producto | Texto | Nombre comercial del producto | No aplica | No | Texto no vacío después de quitar espacios extremos. Conservar el original. |
| categoria | Texto | Categoría comercial del producto | No aplica | Sí | Quitar espacios extremos y unificar mayúsculas en una columna de trabajo. Si falta, conservar el ausente original. |

Una categoría ausente no elimina una venta válida. Para que esa venta aparezca también en el resumen por categoría se utilizará una etiqueta de presentación `Sin categoría` en una columna derivada. Esa etiqueta no significa que se haya descubierto la categoría real. Los productos afectados se identificarán como pendientes de completar en el catálogo.

## 6. MÉTRICAS Y CRITERIOS DE ACEPTACIÓN

Todas las métricas utilizarán únicamente las líneas aceptadas del periodo consultado.

| Métrica | Cálculo | Agrupación | Criterio de aceptación |
| --- | --- | --- | --- |
| Importe total vendido | Suma de importe_calculado | Total, mes, producto y categoría | El detalle y los resúmenes deben coincidir en importe para el mismo periodo. La suma de los grupos debe conservar el total. |
| Unidades vendidas | Suma de cantidad_validada | Total, mes, producto y categoría | Cada línea aceptada tiene cantidad entera positiva; los totales de unidades del detalle y los resúmenes coinciden. |
| Productos distintos vendidos | Conteo distinto de producto_id | Total del periodo y, cuando corresponda, por mes o categoría | Cada producto contado existe en el catálogo y aparece en al menos una línea aceptada del grupo. |

En pandas, los cálculos corresponden a `.sum()` sobre `importe_calculado` y `cantidad_validada`, y `.nunique()` sobre `producto_id`. En SQL se expresarían con `SUM` y `COUNT(DISTINCT ...)` sobre los campos ya validados; el proyecto no requiere construir una base SQL.

No se sumarán los conteos de productos distintos de cada mes para obtener el total del periodo, porque el mismo producto puede venderse en varios meses.

Un periodo sin ventas aceptadas puede tener importe, unidades y productos distintos iguales a 0. Eso no significa que el programa esté mal. Debe conservar las columnas esperadas y explicar si no hubo filas del periodo o si todas quedaron excluidas.

Para comparar meses se calculará el importe actual menos el anterior. El cambio porcentual será esa diferencia dividida entre el importe anterior, multiplicada por 100, solo cuando exista un periodo anterior comparable y su importe sea mayor que 0. Si falta esa información, no se supondrá un porcentaje.

## 7. CALIDAD DE DATOS

1. **Valores ausentes:** revisar campos obligatorios y registrar las capturas incompletas con un motivo. Las correcciones necesitan evidencia. La categoría ausente se trata como se definió en el diccionario para conservar las ventas y su importe.
2. **Duplicados exactos:** si se repite `venta_id` con los mismos datos de negocio, conservar la captura con menor `fila_origen` y registrar las demás como duplicadas.
3. **Duplicados con conflicto:** si el mismo `venta_id` tiene datos distintos de fecha, producto, cantidad, precio o importe, dejar sus capturas pendientes/excluidas hasta revisar la evidencia. No elegir una solamente por su orden o por tener mayor importe.
4. **Fechas inválidas:** excluir fechas que no puedan convertirse o que no existan. Una fecha válida fuera del periodo se clasifica como exclusión por alcance.
5. **Valores numéricos inválidos:** excluir cantidades no numéricas, fraccionarias o no positivas; precios e importes no numéricos o no positivos; e importes que no coincidan con el cálculo definido.
6. **Referencias desconocidas:** excluir líneas con productos que no existan en el catálogo y registrar el motivo, sin inventar el producto.
7. **Catálogo:** comprobar claves únicas y campos obligatorios antes de la unión. No resolver claves repetidas descartando productos sin evidencia.

Las exclusiones conservarán las columnas originales, `fila_origen`, `venta_id`, un motivo verificable y su tipo: calidad o alcance. Cada captura recibida debe quedar exactamente una vez entre aceptadas y excluidas. Los valores atípicos que sí cumplen las reglas no se eliminarán solo por su apariencia.

## 8. ANÁLISIS Y GRÁFICOS

Se proponen tres agregaciones: por producto, por mes y por categoría. Todas conservan las mismas líneas aceptadas y permiten conciliar unidades e importes.

| Análisis | Agrupación y cálculo | Gráfico | Ejes y unidades | Pregunta que responde |
| --- | --- | --- | --- | --- |
| Unidades por producto | Agrupar por producto_id y sumar cantidad_validada; agregar nombre desde el catálogo | Barras | X: producto; Y: piezas vendidas | ¿Cuáles son los productos con más unidades vendidas? |
| Importe por mes | Agrupar por año-mes y sumar importe_calculado; ordenar cronológicamente | Línea temporal | X: año-mes; Y: importe en MXN | ¿Cómo cambia el importe vendido de un mes a otro? |
| Importe por categoría | Agrupar por categoría de trabajo y sumar importe_calculado, incluyendo Sin categoría | Barras horizontales | Y: categoría; X: importe en MXN | ¿Qué categorías generan el mayor importe de ventas? |

El gráfico de productos se ordenará por unidades vendidas y tendrá un desempate definido por nombre e identificador. El de categorías se ordenará por importe. Los tres gráficos indicarán periodo, fuente y unidades.

La línea temporal se interpretará junto con la cobertura de las fuentes. No se dibujará un mes ausente como venta de cero sin haber comprobado que sus registros estén completos. Los gráficos muestran resultados observados; no prueban causas ni anticipan ventas futuras.

## 9. ENTREGA Y PRUEBAS

### Archivos entregables propuestos

El proyecto se preparará en una carpeta propia, `Proyecto_4_Analisis_Papeleria`, dentro de Unidad 6, después de aprobar este diseño.

| Archivo | Contenido |
| --- | --- |
| datos/ventas_papeleria.csv | Capturas originales ficticias, conservadas sin cambios. |
| datos/catalogo_productos.csv | Catálogo original ficticio. |
| analisis_papeleria.py | Programa organizado en funciones y con ejecución principal protegida. |
| test_analisis_papeleria.py | Pruebas automatizadas de reglas y resultados importantes. |
| salidas/ventas_limpias.csv | Detalle aceptado con originales, columnas validadas, nombre y categoría. |
| salidas/ventas_excluidas.csv | Capturas excluidas con su origen, motivo y tipo de exclusión. |
| salidas/resumen_mensual.csv | Métricas por mes. |
| salidas/resumen_productos.csv | Métricas por producto. |
| salidas/resumen_categorias.csv | Métricas por categoría, incluyendo Sin categoría cuando corresponda. |
| salidas/unidades_por_producto.png | Barras de unidades por producto. |
| salidas/importe_mensual.png | Línea temporal de importe mensual. |
| salidas/importe_por_categoria.png | Barras horizontales de importe por categoría. |
| reporte_final.md | Objetivo, fuentes, decisiones, tres hallazgos sustentados, límites y dos recomendaciones proporcionales a los resultados. |
| README.md | Instalación, dependencias, cobertura de datos, reglas principales y comandos para reproducir el análisis. |
| requirements.txt | Bibliotecas y versiones utilizadas, comprobadas durante la implementación. |

No se escribirán hallazgos ni recomendaciones como si ya se hubieran analizado los datos. Se completarán al realizar el proyecto.

### Reglas y resultados a probar

- Un caso pequeño con cálculos esperados conocidos para las tres métricas.
- Conservación de los archivos fuente y de las tablas recibidas por las funciones.
- Partición exacta de capturas: sin pérdidas, repeticiones ni identificadores sustituidos entre aceptadas y excluidas.
- Fechas válidas, límites incluidos/excluidos y cambio de periodo sin modificar las reglas de calidad.
- Cantidades enteras positivas, precios e importes válidos y coincidencia del importe registrado con el calculado.
- Duplicados exactos frente a líneas con datos en conflicto.
- Referencias desconocidas, categoría ausente y rechazo de claves repetidas en el catálogo.
- Unión que conserve filas e importes, sin multiplicar las líneas aceptadas.
- Conciliación de unidades e importes entre detalle y resúmenes, tanto por mes como globalmente.
- Un periodo sin filas aceptadas y un archivo vacío con los encabezados esperados, sin producir resultados inventados.
- Exportaciones sin índice añadido y lectura posterior que conserve los resultados esperados.

### Ejecución del proyecto

El programa seguirá estos pasos: cargar fuentes, conservar originales, validar, separar calidad y alcance, tratar duplicados, unir el catálogo, calcular métricas, comprobar resultados, exportar y generar gráficos. El informe se redactará con esos resultados comprobados.

Durante el curso se podrá utilizar el entorno virtual de Unidad 6. Desde la futura carpeta del proyecto, los comandos propuestos son:

```powershell
..\.venv\Scripts\python.exe .\analisis_papeleria.py
..\.venv\Scripts\python.exe -m unittest -v test_analisis_papeleria.py
```

El README explicará qué fechas ingresar, dónde se guardan las salidas y cómo instalar las dependencias en un entorno nuevo. También indicará que las salidas corresponden al periodo ejecutado y que una nueva ejecución sobre los mismos nombres las reemplaza.
