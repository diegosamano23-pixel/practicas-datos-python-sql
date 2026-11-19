SELECT customers.company_name AS cliente,
orders.order_id AS pedido_id,
order_details.product_id AS producto_id, order_details.quantity AS cantidad, CAST(order_details.unit_price AS NUMERIC(10,2)) AS precio_unitario,
CAST(order_details.unit_price AS NUMERIC(10,2))*order_details.quantity AS importe
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id
INNER JOIN order_details
ON order_details.order_id = orders.order_id
WHERE orders.order_id = 10248
ORDER BY order_details.product_id ASC;

-- Obtener la suma total de las ventas

SELECT SUM(CAST(unit_price AS NUMERIC(10,2))*quantity) AS total_pedido
FROM order_details
WHERE order_id = 10248;
