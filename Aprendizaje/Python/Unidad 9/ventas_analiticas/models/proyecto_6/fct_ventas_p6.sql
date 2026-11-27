{{ config(materialized='incremental',
        unique_key=['origen', 'pedido_id', 'producto_id'],
        incremental_strategy='delete+insert') }}

SELECT 
    s.origen,
    s.pedido_id,
    s.producto_id,
    d.producto_sk,
    s.canal,
    s.fecha,
    s.cantidad,
    d.precio AS precio_unitario,
    (s.cantidad * d.precio) AS importe_bruto
FROM {{ ref('stg_p6_pedidos') }} AS s
LEFT JOIN {{ ref('dim_producto_p6') }} AS d
    ON s.producto_id = d.producto_id
    AND s.fecha >= d.valido_desde
    AND s.fecha < d.valido_hasta
{% if is_incremental() %}
WHERE fecha >= (SELECT MAX(fecha) FROM {{ this }})
{% endif %}

