SELECT ventas.id AS venta_id,
productos.nombre AS producto,
ventas.cantidad AS cantidad_vendida,
productos.precio AS precio_unitario
FROM ventas
INNER JOIN productos
ON ventas.producto_id = productos.id
ORDER BY ventas.id ASC;
