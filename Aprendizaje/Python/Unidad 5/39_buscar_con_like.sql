SELECT company_name AS cliente, city AS ciudad, country AS pais
FROM customers
WHERE company_name LIKE 'A%'
AND country IN ('Mexico', 'Germany')
ORDER BY company_name ASC;
