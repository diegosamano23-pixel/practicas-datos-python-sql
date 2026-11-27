{{ config(materialized='table') }}

SELECT
    producto_id || ' | ' || valido_desde::text AS producto_sk,
    producto_id,
    nombre,
    categoria,
    precio,
    valido_desde,
    COALESCE(LEAD(valido_desde) OVER(PARTITION BY producto_id ORDER BY valido_desde),
            DATE '9999-12-31') AS valido_hasta,
    LEAD(valido_desde) OVER(PARTITION BY producto_id ORDER BY valido_desde) IS NULL AS es_actual
FROM {{ ref('stg_p6_catalogo') }}