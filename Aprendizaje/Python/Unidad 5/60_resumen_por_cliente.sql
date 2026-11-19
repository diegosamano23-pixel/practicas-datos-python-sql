SELECT customers.customer_id AS cliente_id,
customers.company_name AS cliente,
COUNT(DISTINCT orders.order_id) AS cantidad_pedidos,
COUNT(orders.order_id) AS cantidad_lineas,
SUM(order_details.quantity) AS unidades_totales,
SUM(CAST(order_details.unit_price AS NUMERIC(10,2)) * order_details.quantity) AS total_cliente
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id
INNER JOIN order_details
ON order_details.order_id = orders.order_id
WHERE orders.order_id BETWEEN 10248 AND 10250
GROUP BY customers.customer_id, customers.company_name
ORDER BY total_cliente DESC;
