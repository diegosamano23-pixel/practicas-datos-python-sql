# Ejercicio 127: evaluación y diseño del proyecto 4

Material de práctica completamente ficticio. No representa ventas de una empresa real. El ejercicio tiene una parte de evaluación independiente y una parte de diseño, antes de iniciar la implementación del proyecto 4.

## Parte A: encargo de evaluación

La encargada de una papelería necesita comparar julio y agosto de 2026. Quiere conocer pedidos, unidades e importe vendido por mes y por categoría, y entender las incidencias del archivo recibido. Las conclusiones deben distinguir resultados observados y posibles explicaciones.

Fuentes: 127_detalle_pedidos.csv y 127_catalogo_productos.csv. Conserva ambos archivos sin cambios. La documentación y las consultas de sintaxis están permitidas; la implementación y las decisiones deben ser tuyas. Puedes pedir aclaraciones y revisión, sin pedir una solución completa de la evaluación.

## Granularidad e identificadores

Cada fila del detalle es una captura de una línea de producto de un pedido, no un pedido completo.

- captura_id identifica de forma única una fila recibida. Sirve para rastrear cada captura en las salidas.
- linea_id identifica la línea comercial. Cada línea válida debe contarse una sola vez.
- pedido_id identifica el pedido, que puede contener varias líneas y productos. Sus apariciones repetidas pueden ser legítimas.
- Todos los registros de un mismo pedido pertenecen a la misma fecha en este caso.

Si una misma linea_id tiene varias capturas con iguales datos de negocio (pedido, fecha, producto, cantidad y precio), son copias de la misma línea. Conserva la captura con menor captura_id y registra las demás entre las excluidas. captura_id no forma parte de los datos que determinan si dos capturas repiten la misma línea comercial.

## Diccionario de entrada

| Archivo | Campo | Significado y formato esperado |
| --- | --- | --- |
| Detalle | captura_id | Identificador de captura; entero positivo y único en el archivo recibido. |
| Detalle | linea_id | Identificador de línea comercial; entero positivo. |
| Detalle | pedido_id | Identificador del pedido; entero positivo, repetible entre líneas. |
| Detalle | fecha | Fecha del pedido, año-mes-día. |
| Detalle | producto_id | Identificador textual que debe existir en el catálogo. |
| Detalle | cantidad | Unidades de esa línea; número entero estrictamente positivo. |
| Detalle | precio_unitario | Precio por unidad; número estrictamente positivo en unidades monetarias. |
| Catálogo | producto_id | Clave textual única por producto. |
| Catálogo | nombre | Nombre del producto. |
| Catálogo | categoria | Categoría comercial del producto. |

## Reglas del reporte

- Analizar fechas desde 2026-07-01 inclusive hasta 2026-09-01 exclusivo.
- No se incluyen devoluciones, descuentos, impuestos ni envío. importe_linea = cantidad válida * precio_unitario válido.
- Fecha válida, cantidad numérica entera positiva y precio numérico positivo son requisitos para aceptar una línea.
- Cada línea incluida debe corresponder a un producto del catálogo. Una referencia desconocida queda pendiente/excluida con motivo; no inventar nombre ni categoría.
- Validar que el catálogo tenga una fila por producto. La relación de líneas a catálogo es muchas a una: varias líneas pueden referirse al mismo producto. La unión debe conservar las líneas e importes correspondientes, sin multiplicarlos.
- Una captura válida fuera de periodo se excluye por alcance. Una fecha imposible es un problema de calidad. Documenta los motivos sin contar una misma captura dos veces entre las excluidas.
- Conserva datos originales y añade columnas validadas o derivadas cuando haga falta para explicar las decisiones.

## Métricas

- pedidos: identificadores de pedido distintos dentro del grupo consultado.
- unidades: suma de las cantidades de las líneas incluidas en el grupo.
- importe_total: suma de importe_linea de las líneas incluidas en el grupo.
- Un pedido puede contener varias categorías. Los conteos de pedidos de distintas categorías no necesariamente suman el conteo global. Unidades e importes sí deben reconciliarse entre categorías y con el detalle del mismo periodo.

## Entregables de A

1. evaluacion_ventas_127.py: programa reproducible, organizado en funciones y con ejecución principal protegida. Las transformaciones deben poder probarse con datos en memoria.
2. 127_lineas_aceptadas.csv: capturas incluidas con identificadores, datos originales relevantes, producto/categoría e importe_linea.
3. 127_lineas_excluidas.csv: todas las capturas que quedaron fuera, preservando captura_id y motivo verificable.
4. 127_resumen_mensual.csv: periodo, pedidos, unidades e importe_total.
5. 127_resumen_categoria.csv: periodo, categoria, pedidos, unidades e importe_total.
6. 127_grafico.png: visualización que responda una pregunta del encargo, con título, fuente y unidades.
7. 127_evaluacion.md: decisiones y evidencia, resultados, comprobaciones, límites, justificación del gráfico y comando de ejecución.

Exportar CSV sin índice. Incluir comprobaciones reproducibles de partición de capturas, unicidad de líneas finales, cardinalidad de la unión y conciliación de unidades/importes. Diferenciar conteo de líneas de conteo de pedidos. Usa verificaciones o pruebas que fallen o avisen si esos criterios no se cumplen, no solo mensajes de éxito sin condición.

Cuando la entrega esté revisada, se propondrá una pequeña variación de requisito para que expliques y compruebes su efecto. No se fijan tiempos mínimos de trabajo.

## Parte B: diseño inicial del proyecto 4

Después de revisar la evaluación, preparar 127_diseno_proyecto4.md. Tema propuesto: análisis de ventas de una papelería con catálogo de productos; puedes proponer otro problema abordable y justificar fuentes y alcance antes de implementarlo.

El documento debe contener:

- Usuario del reporte y decisión que necesita tomar.
- Objetivo, tres preguntas de negocio, periodo y alcance, incluyendo qué queda fuera.
- Fuentes propuestas y carácter ficticio o público; si son públicas, referencia y condiciones de uso verificadas.
- Qué representa una fila de cada tabla, claves y relación entre tablas.
- Diccionario de datos propuesto: campo, tipo, significado, unidades, valores ausentes y regla de validación. Las estructuras de esta evaluación pueden servir de referencia; el proyecto tendrá sus propios datos.
- Definición de al menos tres métricas y criterios de aceptación comprobables.
- Plan de calidad y exclusiones, unión justificada, dos agregaciones y tres gráficos adecuados a las preguntas.
- Entregables, pruebas de reglas importantes y forma de reproducir el proyecto.

Esta parte diseña el proyecto. La implementación del proyecto 4 comienza después de aprobar el ejercicio 127 completo.
