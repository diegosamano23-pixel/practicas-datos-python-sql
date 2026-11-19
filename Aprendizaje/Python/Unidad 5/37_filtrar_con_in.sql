SELECT company_name AS cliente, city AS ciudad, country AS pais
FROM customers
WHERE country IN ('Mexico', 'Brazil', 'Germany')
ORDER BY company_name ASC;
