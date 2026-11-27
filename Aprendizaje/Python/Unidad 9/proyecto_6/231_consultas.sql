SELECT f.fecha, d.categoria, SUM(f.importe) AS ingreso
FROM dbt_diego_dev.d231_fct_ventas AS f
JOIN dbt_diego_dev.d231_dim_menu AS d
    ON f.producto_id = d.producto_id
GROUP BY f.fecha, d.categoria
ORDER BY f.fecha, d.categoria;

-- | fecha      | categoria   | ingreso   |
-- |:-----------|:------------|:----------|
-- | 2026-12-02 | Bebidas     | 180.00    |
-- | 2026-12-02 | Comida      | 65.00     |
-- | 2026-12-02 | Panadería   | 18.00     |
-- | 2026-12-03 | Bebidas     | 272.00    |
-- | 2026-12-03 | Comida      | 130.00    |
-- | 2026-12-03 | Panadería   | 36.00     |

SELECT COUNT(*) AS filas, SUM(importe) 
FROM dbt_diego_dev.d231_fct_ventas;
-- | filas   | sum    |
-- |:--------|:-------|
-- | 8       | 475.00 |

SELECT COUNT(*) AS filas, SUM(f.importe) AS ingreso
FROM dbt_diego_dev.d231_fct_ventas AS f
JOIN dbt_diego_dev.d231_dim_menu AS d
    ON f.producto_id = d.producto_id
-- | filas   | ingreso   |
-- |:--------|:----------|
-- | 12      | 701.00    |

SELECT
    producto_id,
    nombre,
    COUNT(*) AS num_versiones
FROM dbt_diego_dev.d231_dim_menu
GROUP BY
    producto_id,
    nombre
HAVING COUNT(*) > 1
-- | producto_id   | nombre         | num_versiones   |
-- |:--------------|:---------------|:----------------|
-- | CAF           | Café americano | 2               |

SELECT
    f.fecha,
    d.categoria,
    SUM(f.importe) AS ingreso
FROM dbt_diego_dev.d231_fct_ventas AS f
JOIN dbt_diego_dev.d231_dim_menu AS d
    ON f.producto_sk = d.producto_sk
GROUP BY
    f.fecha,
    d.categoria
ORDER BY
    f.fecha,
    d.categoria;
-- | fecha      | categoria   | ingreso   |
-- |:-----------|:------------|:----------|
-- | 2026-12-02 | Bebidas     | 90.00     |
-- | 2026-12-02 | Comida      | 65.00     |
-- | 2026-12-02 | Panadería   | 18.00     |
-- | 2026-12-03 | Bebidas     | 136.00    |
-- | 2026-12-03 | Comida      | 130.00    |
-- | 2026-12-03 | Panadería   | 36.00     |

SELECT
    COUNT(*) AS filas, SUM(f.importe) AS ingreso 
FROM dbt_diego_dev.d231_fct_ventas AS f
JOIN dbt_diego_dev.d231_dim_menu AS d
    ON f.producto_sk = d.producto_sk;
-- | filas   | ingreso   |
-- |:--------|:----------|
-- | 8       | 475.00    |


-- PARTE B

-- PASO 1

-- Reporte 1: por sucursal
SELECT
    sucursal,
    COUNT(DISTINCT ticket_id) AS tickets,
    ROUND(AVG(importe), 2)    AS ticket_promedio
FROM dbt_diego_dev.d231_fct_ventas
GROUP BY sucursal
ORDER BY sucursal;
-- | sucursal   | tickets   | ticket_promedio   |
-- |:-----------|:----------|:------------------|
-- | centro     | 2         | 54.00             |
-- | norte      | 3         | 64.75             |

-- Reporte 2: total de la cafetería
SELECT
    COUNT(DISTINCT ticket_id)                             AS tickets,
    ROUND(SUM(importe) / COUNT(DISTINCT ticket_id), 2)    AS ticket_promedio
FROM dbt_diego_dev.d231_fct_ventas;
-- | tickets   | ticket_promedio   |
-- |:----------|:------------------|
-- | 3         | 158.33            |

-- El reporte 1 promedia el importe de cada línea de venta en cada sucursal, no el total de cada ticket completo. 
-- En el reporte 2 cuenta como un ticket cada ticket_id distinto a nivel de toda la tabla, sin incluir sucursal en la clave. 