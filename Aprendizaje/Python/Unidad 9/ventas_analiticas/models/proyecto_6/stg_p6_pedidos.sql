SELECT 
    origen,
    pedido_id,
    canal,
    producto_id,
    cantidad,
    fecha_lote AS fecha
FROM {{ ref('p6_pedidos') }}