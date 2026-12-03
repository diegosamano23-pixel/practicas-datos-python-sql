
SELECT 
    canal,
    COUNT(*) AS cuenta_de_filas,
    SUM(importe_bruto) AS suma_importe_bruto
FROM dbt_diego_dev.fct_ventas_p6
GROUP BY canal;

    -- | canal     | cuenta_de_filas   | suma_importe_bruto   |
    -- |:----------|:------------------|:---------------------|
    -- | web       | 5                 | 377.00               |
    -- | sin_canal | 1                 | 1000.00              |
    -- | tienda    | 3                 | 640.00               |

SELECT 
    origen,
    pedido_id,
    producto_id,
    importe_bruto
FROM dbt_diego_dev.fct_ventas_p6
WHERE canal = 'tienda';

-- | origen           | pedido_id   | producto_id   | importe_bruto   |
-- |:-----------------|:------------|:--------------|:----------------|
-- | archivo_sucursal | P201        | C4            | 540.00          |
-- | archivo_sucursal | P101        | A1            | 40.00           |
-- | archivo_sucursal | P203        | B2            | 60.00           |