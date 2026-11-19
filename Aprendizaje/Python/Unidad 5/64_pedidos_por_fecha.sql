SELECT order_id AS pedido_id,
order_date AS fecha_pedido,
customer_id AS cliente_id,
ship_country AS pais_envio
FROM orders
WHERE order_date >= DATE '1996-07-01'
AND order_date < DATE '1996-08-01'
ORDER BY order_date ASC, pedido_id ASC;

-- Consultar la cantidad de pedidos

SELECT COUNT(*) AS cantidad_pedidos
FROM orders
WHERE order_date >= DATE '1996-07-01'
AND order_date < DATE '1996-08-01';
