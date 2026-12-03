SELECT 
d.canal, 
SUM(f.importe_bruto) AS suma_importe_bruto, 
SUM(f.cantidad) AS suma_cantidad,
ROUND(SUM(f.importe_bruto)/SUM(f.cantidad), 2) AS precio_medio,
ROUND(AVG(f.precio_unitario), 2) AS promedio_precio_unitario
FROM dbt_diego_dev.fct_ventas_p6 AS f
INNER JOIN dbt_diego_dev.dim_canal_p6 AS d ON f.canal = d.canal
GROUP BY d.canal;