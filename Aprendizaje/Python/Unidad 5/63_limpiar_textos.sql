SELECT company_name AS cliente_original,
TRIM(company_name) AS cliente_limpio,
UPPER(TRIM(country)) AS pais_mayusculas,
LENGTH(TRIM(company_name)) AS longitud_cliente,
COALESCE(region, 'Sin region registrada') AS region_mostrada
FROM customers
WHERE country IN ('Mexico', 'Germany', 'Brazil')
ORDER BY pais_mayusculas ASC, cliente_limpio ASC;
