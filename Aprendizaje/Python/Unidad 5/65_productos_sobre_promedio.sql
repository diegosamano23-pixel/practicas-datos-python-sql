SELECT product_name AS producto,
CAST(unit_price AS NUMERIC(10,2)) AS precio
FROM products
WHERE CAST(unit_price AS NUMERIC(10,2)) > (SELECT
    AVG(CAST(unit_price AS NUMERIC(10,2))) AS promedio_precio
    FROM products
)
ORDER BY precio DESC, product_name ASC;

-- Mostrar el promedio

SELECT AVG(CAST(unit_price AS NUMERIC(10,2))) AS promedio_precio
FROM products
