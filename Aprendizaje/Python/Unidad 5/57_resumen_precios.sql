SELECT *
FROM order_details
WHERE order_id = 10248;

SELECT CAST(AVG(CAST(unit_price AS NUMERIC(10,2))) AS NUMERIC(10,2)) AS precio_promedio,
MIN(CAST(unit_price AS NUMERIC(10,2))) AS precio_minimo,
MAX(CAST(unit_price AS NUMERIC(10,2))) AS precio_maximo
FROM order_details
WHERE order_id = 10248;
