SELECT customer_id AS cliente_id,
company_name AS cliente,
country AS pais
FROM customers
WHERE customer_id IN (
SELECT customer_id
FROM orders
WHERE order_date >= DATE '1996-07-01' AND order_date < DATE '1996-08-01'
)
ORDER BY cliente ASC, cliente_id ASC;
