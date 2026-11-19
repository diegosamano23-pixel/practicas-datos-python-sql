# Control de exportación del ejercicio 126

Todos los pedidos, reglas y comprobantes de este caso son ficticios. El material se creó para practicar análisis independiente; no representa una empresa real.

## Encargo

Una sucursal necesita conocer cuántos pedidos confirmados y qué importe corresponden a julio de 2026, tanto en total como por categoría. También necesita entender qué problemas de calidad afectan al archivo recibido y cómo se trataron.

## Origen y diccionario

126_ventas_sucursal.csv es un consolidado de capturas e incluye registros de julio y de un mes adyacente. Cada fila pretende representar un pedido completo; importe ya es su total, expresado en unidades monetarias.

- pedido_id: identificador del pedido en la sucursal. Una misma operación tiene el mismo identificador y debe contarse una sola vez.
- fecha: fecha del pedido, escrita como año-mes-día.
- categoria: categoría comercial a la que pertenece el pedido.
- importe: total capturado del pedido.

## Reglas y catálogo

- Se analizan fechas desde 2026-07-01 inclusive hasta 2026-08-01 exclusivo.
- Los importes de este caso corresponden a ventas confirmadas positivas; no se incluyen devoluciones.
- Las categorías del catálogo son PAPELERIA, LIMPIEZA y TECNOLOGIA. Cambios de mayúsculas/minúsculas o espacios en los extremos no crean una nueva categoría comercial.
- Si hay capturas incompatibles de una misma operación, se contrasta con evidencia antes de elegir o corregir. No asumir que la última fila es la correcta.
- Una fila de otro periodo puede ser válida y quedar fuera del alcance del reporte: eso no la convierte en un error de captura.

## Comprobante de referencia simulado

El comprobante del pedido 105 confirma una única operación del 2026-07-05, categoría TECNOLOGIA e importe total 300. Este control puede usarse para respaldar decisiones sobre capturas de esa operación.

## Trazabilidad

Conservar el CSV de entrada. En las salidas, conservar los valores originales relevantes y añadir columnas de trabajo cuando haga falta. Las filas excluidas del reporte deben quedar identificadas con un motivo verificable; distinguir calidad y alcance temporal.

El informe debe diferenciar hechos observados de hipótesis sobre su causa. Las cifras del resumen deben poder reproducirse ejecutando el script con estos materiales.
