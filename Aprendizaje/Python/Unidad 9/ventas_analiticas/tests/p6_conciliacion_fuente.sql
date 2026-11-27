WITH hechos_agrupados AS (
    SELECT 
        fecha,
        origen,
        COUNT(*) AS filas_fct,
        SUM(cantidad) AS unidades_fct
    FROM {{ ref('fct_ventas_p6') }}
    GROUP BY 
        fecha,
        origen
)
SELECT 
    COALESCE(f.fecha, c.fecha) AS fecha,
    COALESCE(f.origen, c.origen) AS origen,
    f.filas_fct,
    c.filas AS filas_fuente,
    f.unidades_fct,
    c.unidades AS unidades_fuente
FROM hechos_agrupados AS f
FULL OUTER JOIN {{ ref('p6_control_fuente') }} AS c
    ON f.fecha = c.fecha
    AND f.origen = c.origen
WHERE 
    COALESCE(f.filas_fct, 0) != COALESCE(c.filas, 0)
    OR COALESCE(f.unidades_fct, 0) != COALESCE(c.unidades, 0)