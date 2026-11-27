-- PASO 1

SELECT producto_id, COUNT(DISTINCT categoria) AS categirias
FROM dbt_diego_dev.stg_ventas_217
GROUP BY producto_id
HAVING COUNT(DISTINCT categoria) > 1;

-- PASO 5 

SELECT d.categoria, SUM(f.cantidad) AS unidades_vendidas, SUM(f.importe) AS importe_total
FROM dbt_diego_dev.dim_producto_219 AS d
INNER JOIN dbt_diego_dev.fct_ventas_219 AS f ON d.producto_id = f.producto_id
GROUP BY d.categoria
ORDER BY d.categoria;