SELECT COUNT(*) AS cantidad_productos
FROM products
WHERE unit_price > 20 AND units_in_stock > 0;
