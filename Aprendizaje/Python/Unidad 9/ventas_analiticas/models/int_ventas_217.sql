SELECT
    fila_id,
    fecha,
    producto_id,
    categoria,
    cantidad,
    precio_unitario,
    cantidad * precio_unitario AS importe
FROM {{ ref('stg_ventas_217') }}