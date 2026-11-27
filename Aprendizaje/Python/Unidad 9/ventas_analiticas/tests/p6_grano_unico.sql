
SELECT origen, pedido_id, producto_id, COUNT(*) AS veces
FROM {{ ref('fct_ventas_p6') }}
GROUP BY origen, pedido_id, producto_id
HAVING COUNT(*) > 1