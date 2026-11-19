SELECT category_id AS categoria_id,
product_id AS producto_id,
product_name AS producto,
CAST(unit_price AS NUMERIC(10,2)) AS precio,
ROW_NUMBER() OVER(
    PARTITION BY category_id
    ORDER BY CAST(unit_price AS NUMERIC(10,2)) DESC, product_id ASC
) AS posicion
FROM products
WHERE category_id IN (1,2)
AND unit_price IS NOT NULL
ORDER BY categoria_id ASC, posicion ASC;
