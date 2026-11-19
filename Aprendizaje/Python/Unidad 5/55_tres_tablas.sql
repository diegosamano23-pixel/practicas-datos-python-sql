SELECT customers.company_name AS cliente,
orders.order_id AS pedido_id,
order_details.product_id AS producto_id, order_details.quantity AS cantidad
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id
INNER JOIN order_details
ON order_details.order_id = orders.order_id
ORDER BY order_details.product_id DESC;

-- DESPUÉS FILTRAR PEDIDO 10248
SELECT customers.company_name AS cliente,
orders.order_id AS pedido_id,
order_details.product_id AS producto_id, order_details.quantity AS cantidad
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id
INNER JOIN order_details
ON order_details.order_id = orders.order_id
WHERE orders.order_id = 10248
ORDER BY order_details.product_id ASC;
