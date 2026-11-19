
## ¿Qué necesita conocer la empresa?

- La empresa solicita conocer cuánto se vendió, los principales clientes y la evolución de los importes durante el mes de julio de 1996.
    - Se analiza el periodo tomando 1 de julio de 1996 hasta 1 de agosto de 1996 sin tomarlo.

## REPORTE No. 1 - Cantidad de pedidos del mes

- Aquí se debe de mostrar la cantidad total de pedidos durante ese mes, haciendo uso de COUNT() para contar los pedidos registrados en la tabla de órdenes, filtrando por el rango de fecha.

- Requisito verificable: Deben de ser 22 pedidos durante el rango de fechas a trabajar.

## Reporte No. 2 - Resumen mensual: pedidos, líneas, unidades e importe.

- Aquí lo que se debe de hacer el contar la cantidad de pedidos distintos dentro de los detalles, contar la cantidad de detalles de todos los pedidos, contar las unidades totales que se vendieron y mostrar el importe que se vendió en ese periodo.
Para eso se debe de usar DISTINCT al momento de contar los id de las órdenes en los detalles.

La tabla debe de contener estos encabezados: cantidad_pedidos, cantidad_lineas, unidades_totales e importe_total.

- Para calcular el importe es necesario convertir el dato de la tabla a un número con 2 decimales (NUMERIC(10,2)) y después multiplicarlo por la cantidad, antes de que se aplique algún descuento.

- Requisito verificable: Deben de mostrar la misma cantidad de pedidos que da el reporte 1.

## Reporte No. 3 - Los cinco clientes con mayor importe.

- Aquí se debe de consultar la tabla de clientes para extraer el id y el nombre del cliente, se le debe de unir la tabla de órdenes y la de detalles de órdenes; tabla de órdenes y la de detalles se relacionan para agrupar los pedidos mediante su id, y la tabla de clientes con la de órdenes, se relaciona para agrupar el total_importe (el cual se debe de calcular sumando los importes agrupados por el id de orden) agrupados por cliente. Se ordenan por total_importe descendetemente limitando los resultados a 5.
La tabla debe de contener estos encabezados: cliente_id, cliente, cantidad_pedidos, unidades_totales, importe_total.

## Reporte No. 4 - Clientes sin pedidos durante ese mes.

- Aquí se mostrarán los clientes que no hicieron pedidos en el rango de fechas indicado, se utiliza WHERE NOT EXISTS, dentro se identifican los clientes que sí hicieron pedidos en esas fechas, y el NOT EXITS los elimina de los datos a mostrar (OJO: NO ELIMINA NADA DE LA BASE DE DATOS, SOLO DEL RESULTADO A MOSTRAR).
La tabla debe de contener estos encabezados: cliente_id, cliente, pais

## Reporte No. 5 - Importes diarios, acumulado y diferencia respecto al día anterior disponible.

- Aquí lo principal es ordenar las ordenes por fecha de manera ascendente, dentro del rango de fechas. Una vez tenidas se suman los importes, agrupando por fecha. El importe acumulado será la suma del acumulado más el importe de la fila actual. La diferencia será la resta del importe actual con el importe anterior.
- Requisito verificable: El último resultado del acumulado debe de ser igual al resultado del importe del Reporte #2.
La tabla debe de contener: fecha, importe_diario, importe_acumulado, diferencia
