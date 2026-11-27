-- Regla 2: importe = cantidad * precio_unitario. Devuelve lo que lo rompe 

SELECT 
    fila_id,
    fecha,
    producto_id,
    cantidad,
    precio_unitario,
    importe
FROM {{ ref('fct_ventas_219') }}
WHERE importe <> cantidad * precio_unitario