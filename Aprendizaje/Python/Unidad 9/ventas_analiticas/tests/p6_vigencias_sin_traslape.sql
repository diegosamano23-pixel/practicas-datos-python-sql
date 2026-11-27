
SELECT a.producto_id, a.producto_sk AS version_a, b.producto_sk AS version_b
FROM {{ ref('dim_producto_p6') }} AS a
JOIN {{ ref('dim_producto_p6') }} AS b
    ON a.producto_id = b.producto_id
    AND a.producto_sk < b.producto_sk
    AND a.valido_desde < b.valido_hasta
    AND b.valido_desde < a.valido_hasta
