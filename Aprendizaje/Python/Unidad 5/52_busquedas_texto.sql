SELECT product_name AS producto, unit_price AS precio, units_in_stock AS existencia FROM products
WHERE product_name ILIKE 'queso%'
ORDER BY product_name ASC;

SELECT product_name AS producto, unit_price AS precio, units_in_stock AS existencia FROM products
WHERE product_name ILIKE 't_f_'
ORDER BY product_name ASC;
