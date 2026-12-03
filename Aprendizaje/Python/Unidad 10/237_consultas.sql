SELECT 'dim_canal_p6' AS tabla, COUNT(*) AS filas FROM dbt_diego_dev.dim_canal_p6
UNION ALL
SELECT 'dim_fecha_p6', COUNT(*) FROM dbt_diego_dev.dim_fecha_p6
UNION ALL
SELECT 'dim_producto_p6', COUNT(*) FROM dbt_diego_dev.dim_producto_p6
UNION ALL
SELECT 'fct_ventas_p6', COUNT(*) FROM dbt_diego_dev.fct_ventas_p6;

-- | tabla           | filas   |
-- |:----------------|:--------|
-- | dim_canal_p6    | 3       |
-- | dim_fecha_p6    | 30      |
-- | dim_producto_p6 | 5       |
-- | fct_ventas_p6   | 9       |