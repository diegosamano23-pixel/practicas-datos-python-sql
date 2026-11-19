SELECT product_name AS producto, unit_price AS precio, units_in_stock AS existencias
FROM products
WHERE unit_price > 20 AND (units_in_stock = 0 OR units_in_stock > 50)
ORDER BY unit_price DESC;
