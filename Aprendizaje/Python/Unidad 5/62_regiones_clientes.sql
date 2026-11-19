SELECT company_name AS cliente,
country AS pais,
region AS region_original,
COALESCE(region, 'Sin region registrada') AS region_mostrada
FROM customers
ORDER BY country ASC, company_name ASC;
