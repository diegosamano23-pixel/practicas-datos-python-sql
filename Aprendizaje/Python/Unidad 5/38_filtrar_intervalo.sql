SELECT product_name AS producto, unit_price AS precio
FROM products
WHERE unit_price BETWEEN 20 AND 50
ORDER BY unit_price ASC;
