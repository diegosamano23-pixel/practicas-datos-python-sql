-- Ejercicio 232. Valor actual del KPI: Ticket promedio en canal web
-- Base: northwind | Esquema: dbt_diego_dev

SELECT
    canal,
    SUM(importe_bruto) AS ingreso_bruto,
    COUNT(DISTINCT (origen, pedido_id)) AS pedidos,
    ROUND(SUM(importe_bruto) / COUNT(DISTINCT (origen, pedido_id)),2) AS ticket_promedio_actual,
    150.00 AS meta,
    CASE
        WHEN ROUND(SUM(importe_bruto) / COUNT(DISTINCT (origen, pedido_id)), 2) >= 150.00
            THEN 'Cumple'
        ELSE 'No cumple'
    END AS estado_meta
FROM dbt_diego_dev.fct_ventas_p6
WHERE canal = 'web'
GROUP BY canal;

-- Resultado anotado:
-- | canal | ingreso_bruto | pedidos | ticket_promedio_actual | meta   | estado_meta |
-- |:------|:--------------|:--------|:-----------------------|:-------|:------------|
-- | web   | 377.00        | 3       | 125.67                 | 150.00 | No cumple   |

SELECT COUNT(*)
FROM dbt_diego_dev.fct_ventas_p6
WHERE canal = 'web'
GROUP BY canal;
-- | count   |
-- |:--------|
-- | 5       |