-- REPORTE No. 1 - Cantidad de pedidos del mes
SELECT COUNT(*) AS cantidad_pedidos
FROM orders
WHERE order_date >= '1996-07-01'
AND order_date < '1996-08-01';

-- Reporte No. 2 - Resumen mensual: pedidos, líneas, unidades e importe.
SELECT COUNT(DISTINCT(order_details.order_id)) AS cantidad_pedidos,
COUNT(order_details.order_id) AS cantidad_lineas,
SUM(order_details.quantity) AS unidades_totales,
SUM(order_details.quantity * CAST(order_details.unit_price AS NUMERIC(10,2))) AS importe_total
FROM order_details
INNER JOIN orders
ON order_details.order_id = orders.order_id
WHERE order_date >= '1996-07-01'
AND order_date < '1996-08-01';

-- Reporte No. 3 - Los cinco clientes con mayor importe.
SELECT customers.customer_id AS cliente_id,
customers.company_name AS cliente,
COUNT(DISTINCT(order_details.order_id)) AS cantidad_pedidos,
SUM(order_details.quantity) AS unidades_totales,
SUM(order_details.quantity * CAST(order_details.unit_price AS NUMERIC(10,2))) AS importe_total
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id
INNER JOIN order_details
ON order_details.order_id = orders.order_id
WHERE order_date >= '1996-07-01'
AND order_date < '1996-08-01'
GROUP BY cliente_id
ORDER BY importe_total DESC, cliente_id ASC
LIMIT 5;

        -- Reporte No. 4.0 Consultar el total de customers
SELECT COUNT(*) FROM customers;

-- Reporte No. 4 - Clientes sin pedidos durante ese mes.
SELECT customer_id AS cliente_id,
company_name AS cliente,
country AS pais
FROM customers
WHERE NOT EXISTS(
    SELECT 1
    FROM orders
    WHERE orders.customer_id = customers.customer_id
    AND order_date >= '1996-07-01'
    AND order_date < '1996-08-01'
)
ORDER BY cliente ASC, cliente_id ASC;

-- Reporte No. 4.1 - Clientes con pedidos durante ese mes.
SELECT customer_id AS cliente_id,
company_name AS cliente,
country AS pais
FROM customers
WHERE EXISTS(
    SELECT 1
    FROM orders
    WHERE orders.customer_id = customers.customer_id
    AND order_date >= '1996-07-01'
    AND order_date < '1996-08-01'
)
ORDER BY cliente ASC, cliente_id ASC;

-- Reporte No. 5 - Importes diarios, acumulado y diferencia respecto al día anterior disponible.
WITH resumen_diario AS (
    SELECT orders.order_date AS fecha,
	SUM(quantity * CAST(unit_price AS NUMERIC(10,2))) AS importe_diario
    FROM order_details
    INNER JOIN orders
    ON order_details.order_id = orders.order_id
    WHERE order_date >= '1996-07-01'
    AND order_date < '1996-08-01'
    GROUP BY orders.order_date
    ORDER BY orders.order_date ASC
)
SELECT fecha, importe_diario,
SUM(importe_diario) OVER(
    ORDER BY fecha ASC
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
) AS acumulado,
importe_diario - LAG(importe_diario) OVER(
    ORDER BY fecha ASC
) AS diferencia
FROM resumen_diario
ORDER BY fecha ASC;
