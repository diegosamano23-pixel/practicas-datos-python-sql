-- PASO 3

--Granularidad: Una fila representa una venta de un producto. (Identificada por fila_id)

SELECT 
    fila_id,
    fecha,
    producto_id,
    cantidad,
    precio_unitario,
    importe
FROM {{ ref('int_ventas_217') }}