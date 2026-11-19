SELECT DISTINCT country AS pais
FROM customers
ORDER BY country ASC;

SELECT COUNT(DISTINCT country) AS cantidad_paises
FROM customers;
