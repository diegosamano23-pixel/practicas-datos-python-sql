-- PASO 2 

SELECT DISTINCT
    producto_id,
    categoria
FROM {{ ref('stg_ventas_217') }}
ORDER BY producto_id