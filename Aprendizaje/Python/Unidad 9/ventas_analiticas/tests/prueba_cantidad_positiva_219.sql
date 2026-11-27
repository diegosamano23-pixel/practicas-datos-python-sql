-- Regla 1: Cantidad  mayor que 0. Devuelve lo que lo rompe

SELECT 
    fila_id,
    fecha,
    producto_id,
    cantidad,
    precio_unitario,
    importe
FROM {{ ref('fct_ventas_219') }}
WHERE cantidad <= 0