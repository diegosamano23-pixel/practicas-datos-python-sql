SELECT *
FROM order_details
WHERE order_id BETWEEN 10248 AND 10250
ORDER BY order_id ASC, product_id ASC;

-- Contar las filas de detalle que tiene el pedido

SELECT COUNT(*) AS cantidad_lineas
FROM order_details
WHERE order_id BETWEEN 10248 AND 10250
GROUP BY order_id
ORDER BY order_id ASC;

-- Suma de la cantidad
SELECT SUM(quantity) AS unidades_totales
FROM order_details
WHERE order_id BETWEEN 10248 AND 10250
GROUP BY order_id
ORDER BY order_id ASC;

-- Calcula el total por pedido

SELECT order_id AS pedido_id,
COUNT(*) AS cantidad_lineas,
SUM(quantity) AS unidades_totales,
SUM(CAST(unit_price AS NUMERIC(10,2)) * quantity) AS total_pedido
FROM order_details
WHERE order_id BETWEEN 10248 AND 10250
GROUP BY order_id
ORDER BY order_id ASC;
