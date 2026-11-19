SELECT company_name AS cliente, city AS ciudad, country AS pais, region FROM customers;

SELECT company_name AS cliente, city AS ciudad, country AS pais, region FROM customers
WHERE country IN ('Mexico', 'Germany') AND (region IS NULL)
ORDER BY company_name ASC;

-- Parte 2

SELECT COUNT(*) AS total_clientes,
COUNT(region) AS clientes_con_region
FROM customers;
