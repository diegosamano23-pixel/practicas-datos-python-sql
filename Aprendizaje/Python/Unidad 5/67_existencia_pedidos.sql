SELECT customer_id AS cliente_id,
company_name AS cliente,
country AS pais
FROM customers
WHERE EXISTS(
    SELECT 1
    FROM orders
    WHERE orders.customer_id = customers.customer_id
    AND orders.order_date >= '1996-07-01'
    AND orders.order_date < '1996-08-01'
)
ORDER BY cliente ASC, cliente_id ASC;

-- Clientes sin pedido
SELECT customer_id AS cliente_id,
company_name AS cliente,
country AS pais
FROM customers
WHERE NOT EXISTS(
    SELECT 1
    FROM orders
    WHERE orders.customer_id = customers.customer_id
    AND orders.order_date >= '1996-07-01'
    AND orders.order_date < '1996-08-01'
)
ORDER BY cliente ASC, cliente_id ASC;
