SELECT 
    canal,
    COUNT(*) AS filas,
    COUNT(DISTINCT pedido_id) AS pedidos_distintos,
    COUNT(DISTINCT (origen, pedido_id)) AS pedido_clave,
    ROUND(SUM(importe_bruto) / COUNT(DISTINCT (origen, pedido_id)), 2) AS ticket_promedio
FROM dbt_diego_dev.fct_ventas_p6
GROUP BY canal;


SELECT 
    COUNT(*) AS filas,
    COUNT(DISTINCT pedido_id) AS pedidos_distintos,
    COUNT(DISTINCT (origen, pedido_id)) AS pedido_clave,
    ROUND(SUM(importe_bruto) / COUNT(DISTINCT (origen, pedido_id)), 2) AS ticket_promedio
FROM dbt_diego_dev.fct_ventas_p6;