WITH resumen_pedidos AS (
    SELECT order_id AS pedido_id,
    COUNT(*) AS cantidad_lineas,
    SUM(quantity) AS unidades_totales,
    SUM(CAST(unit_price AS NUMERIC(10,2)) * quantity) AS total_pedido
    FROM order_details
    WHERE order_id BETWEEN 10248 AND 10250
    GROUP BY order_id
)
SELECT pedido_id, cantidad_lineas, unidades_totales, total_pedido
FROM resumen_pedidos
WHERE total_pedido > 1800
ORDER BY total_pedido DESC, pedido_id ASC;
