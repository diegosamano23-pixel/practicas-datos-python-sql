-- Prueba 1
WITH resumen_pedidos AS (
    SELECT order_id AS pedido_id,
    COUNT(*) AS cantidad_lineas,
    SUM(quantity) AS unidades_totales,
    SUM(CAST(unit_price AS NUMERIC(10,2)) * quantity) AS total_pedido,
    SUM(SUM(CAST(unit_price AS NUMERIC(10,2)) * quantity)) OVER (
        ORDER BY order_id ASC
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS total_acumulado
    FROM order_details
    WHERE order_id BETWEEN 10248 AND 10250
    GROUP BY order_id
)
SELECT pedido_id, total_pedido, total_acumulado
FROM resumen_pedidos
ORDER BY pedido_id ASC;

-- Prueba 2
WITH resumen_pedidos AS (
    SELECT order_id AS pedido_id,
    COUNT(*) AS cantidad_lineas,
    SUM(quantity) AS unidades_totales,
    SUM(CAST(unit_price AS NUMERIC(10,2)) * quantity) AS total_pedido
    FROM order_details
    WHERE order_id BETWEEN 10248 AND 10250
    GROUP BY order_id
)
SELECT pedido_id, total_pedido,
SUM(total_pedido) OVER (
    ORDER BY pedido_id ASC
    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
) AS total_acumulado
FROM resumen_pedidos
ORDER BY pedido_id ASC;
