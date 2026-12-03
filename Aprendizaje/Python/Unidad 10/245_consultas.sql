-- Paso 1

SELECT 
    f.canal,
    COUNT(*) AS lineas,
    COUNT(DISTINCT (f.origen, f.pedido_id)) AS pedidos,
    ROUND(SUM(f.importe_bruto) / COUNT(DISTINCT (f.origen, f.pedido_id)), 2) AS ticket_promedio
FROM dbt_diego_dev.fct_ventas_p6 AS f
INNER JOIN dbt_diego_dev.dim_producto_p6 AS d ON f.producto_sk = d.producto_sk
WHERE
    categoria = 'Papelería'
GROUP BY canal;

SELECT 
    COUNT(*) AS lineas,
    COUNT(DISTINCT (f.origen, f.pedido_id)) AS pedidos,
    ROUND(SUM(f.importe_bruto) / COUNT(DISTINCT (f.origen, f.pedido_id)), 2) AS ticket_promedio
FROM dbt_diego_dev.fct_ventas_p6 AS f
INNER JOIN dbt_diego_dev.dim_producto_p6 AS d ON f.producto_sk = d.producto_sk
WHERE
    categoria = 'Papelería';

-- Paso 2

SELECT 
    f.canal,
    COUNT(*) AS lineas,
    COUNT(DISTINCT (f.origen, f.pedido_id)) AS pedidos,
    ROUND(SUM(f.importe_bruto) / COUNT(DISTINCT (f.origen, f.pedido_id)), 2) AS ticket_promedio
FROM dbt_diego_dev.fct_ventas_p6 AS f
INNER JOIN dbt_diego_dev.dim_fecha_p6 AS d ON f.fecha = d.fecha
WHERE
    f.fecha = '2026-11-12'
GROUP BY canal;

SELECT 
    COUNT(*) AS lineas,
    COUNT(DISTINCT (f.origen, f.pedido_id)) AS pedidos,
    ROUND(SUM(f.importe_bruto) / COUNT(DISTINCT (f.origen, f.pedido_id)), 2) AS ticket_promedio
FROM dbt_diego_dev.fct_ventas_p6 AS f
INNER JOIN dbt_diego_dev.dim_fecha_p6 AS d ON f.fecha = d.fecha
WHERE
    f.fecha = '2026-11-12';

-- Paso 3
SELECT 
    f.canal,
    COUNT(*) AS lineas,
    COUNT(DISTINCT (f.origen, f.pedido_id)) AS pedidos,
    ROUND(SUM(f.importe_bruto) / COUNT(DISTINCT (f.origen, f.pedido_id)), 2) AS ticket_promedio
FROM dbt_diego_dev.fct_ventas_p6 AS f
INNER JOIN dbt_diego_dev.dim_producto_p6 AS d ON f.producto_sk = d.producto_sk
INNER JOIN dbt_diego_dev.dim_fecha_p6 AS df ON f.fecha = df.fecha
WHERE
    d.categoria = 'Papelería'
	AND f.fecha = '2026-11-12'
GROUP BY canal;