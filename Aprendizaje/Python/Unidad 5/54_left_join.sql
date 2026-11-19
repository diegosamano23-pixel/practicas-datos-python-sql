SELECT productos.id AS identificador, productos.nombre AS producto,
ventas.id AS identificador_venta, ventas.cantidad AS cantidad_vendida
FROM productos
LEFT JOIN ventas
ON productos.id = ventas.producto_id
ORDER BY productos.id ASC, ventas.id ASC;
