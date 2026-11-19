SELECT product_name AS producto,
units_in_stock AS existencias,
CASE
    WHEN units_in_stock = 0 THEN 'Sin existencias'
    WHEN units_in_stock BETWEEN 1 AND 10 THEN 'Existencias bajas'
    ELSE 'Existencias suficientes'
END AS estado_stock
FROM products
WHERE units_in_stock IS NOT NULL
ORDER BY units_in_stock ASC, product_name ASC;
