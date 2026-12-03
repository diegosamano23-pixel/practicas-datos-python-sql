SELECT d.canal, SUM(f.importe_bruto) AS suma_importe_bruto
FROM dbt_diego_dev.fct_ventas_p6 AS f
INNER JOIN dbt_diego_dev.dim_canal_p6 AS d ON f.canal = d.canal
GROUP BY d.canal;

SELECT d.categoria, SUM(f.importe_bruto) AS suma_importe_bruto
FROM dbt_diego_dev.fct_ventas_p6 AS f
INNER JOIN dbt_diego_dev.dim_producto_p6 AS d ON f.producto_sk = d.producto_sk
GROUP BY d.categoria;