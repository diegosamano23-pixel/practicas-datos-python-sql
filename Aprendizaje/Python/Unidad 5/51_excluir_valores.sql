SELECT company_name AS cliente, country AS pais, region
FROM customers
WHERE country NOT IN ('Mexico', 'Germany', 'Brazil') AND region IS NOT NULL
ORDER BY company_name ASC;

SELECT COUNT(company_name) AS cliente
FROM customers
WHERE country NOT IN ('Mexico', 'Germany', 'Brazil') AND region IS NOT NULL;

SELECT COUNT(company_name) AS cliente
FROM customers
WHERE country NOT IN ('Mexico', 'Germany', 'Brazil', NULL) AND region IS NOT NULL;
