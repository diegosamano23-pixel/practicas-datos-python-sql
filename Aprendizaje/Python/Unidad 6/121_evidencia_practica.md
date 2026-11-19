# Evidencia del ejercicio 121 — todo es ficticio

Este material fue creado para practicar revisión de calidad. No contiene ventas ni comprobantes reales. Los importes se expresan en unidades monetarias.

## Alcance y regla del caso

El archivo 121_ventas_revision.csv reúne diez pedidos confirmados. Cada fila representa un pedido, pedido_id es su identificador y fecha indica cuándo se registró. importe es el valor capturado originalmente.

En este caso se registran ventas con importe estrictamente positivo. No se incluyen devoluciones, cancelaciones ni ajustes contables. Un valor negativo incumple la regla de este conjunto; no generalizar esta regla a todas las bases de datos.

## Comprobantes simulados para contrastar

- Pedidos 1 a 8: sus importes coinciden con los comprobantes de práctica.
- Pedido 9: el comprobante de práctica confirma un pedido mayorista de diez unidades a 50 cada una, total 500. Es una operación válida aunque su importe sea mayor que el resto.
- Pedido 10: el comprobante de práctica confirma un total de 140. En el CSV se capturó -40 por error. La evidencia permite corregir el valor en una columna nueva; no sobrescribir importe ni el archivo de entrada.

## Criterio de revisión

Un punto separado en un boxplot es una señal para investigar. La decisión de conservar o corregir se fundamenta en la regla del caso y los comprobantes simulados anteriores, no solo en su distancia respecto del resto.

Sin evidencia de respaldo no debe inventarse una corrección. Registrar el caso como pendiente y solicitar una comprobación sería preferible a cambiar el dato arbitrariamente.

Para estudiar sensibilidad, se puede construir un escenario temporal sin el pedido mayorista. Ese escenario debe identificarse como hipotético; no reemplaza el conjunto final revisado, que conserva todos los pedidos válidos.
