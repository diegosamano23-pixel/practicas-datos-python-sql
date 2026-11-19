SELECT product_name AS producto, unit_price AS precio
FROM products
WHERE unit_price > 20
ORDER BY unit_price DESC;
