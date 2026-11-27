-- Paso 1. Dibujo de estrella de una papelería.
--     dim_producto_207         dim_sucursal_207
--    (producto, categoria)     (sucursal, ciudad)
--           \                     /
--          producto              sucursal
--             \                 /
--         hechos_ventas_207 (hechos)
-- (pedido_id, linea, fecha, sucursal, producto, cantidad, importe)

CREATE TEMP TABLE dim_producto_207 (
    producto TEXT PRIMARY KEY,
    categoria TEXT NOT NULL
);

CREATE TEMP TABLE dim_sucursal_207(
    sucursal TEXT PRIMARY KEY,
    ciudad TEXT NOT NULL
);

CREATE TEMP TABLE hechos_ventas_207 (
    pedido_id INTEGER NOT NULL,
    linea INTEGER NOT NULL,
    fecha DATE NOT NULL,
    sucursal TEXT NOT NULL REFERENCES dim_sucursal_207(sucursal),
    producto TEXT NOT NULL REFERENCES dim_producto_207(producto),
    cantidad INTEGER NOT NULL,
    importe NUMERIC(10, 2) NOT NULL,
    PRIMARY KEY(pedido_id, linea)
);

INSERT INTO dim_producto_207(producto, categoria)
VALUES ('Cuaderno', 'Papelería'), ('Pluma', 'Escritura'), ('Mochila', 'Mochilas');

INSERT INTO dim_sucursal_207(sucursal, ciudad)
VALUES ('Centro', 'Puebla'), ('Norte', 'Cholula');

INSERT INTO hechos_ventas_207(pedido_id, linea, fecha, sucursal, producto, cantidad, importe)
VALUES 
    (301, 1, '2026-11-10', 'Centro', 'Cuaderno', 2, 70.00),
    (301, 2, '2026-11-10', 'Centro', 'Pluma', 5, 60.00),
    (302, 1, '2026-11-10', 'Norte', 'Mochila', 1, 450.00),
    (303, 1, '2026-11-11', 'Norte', 'Pluma', 3, 36.00);

-- Inserción que causará un error porqque no existe el producto de Regla en la tabla dim_producto_207
INSERT INTO hechos_ventas_207(pedido_id, linea, fecha, sucursal, producto, cantidad, importe)
VALUES 
    (304, 1, '2026-11-11', 'Centro', 'Regla', 1, 18.00);
--

SELECT s.ciudad, p.categoria, SUM(v.importe) AS importe 
FROM hechos_ventas_207 AS v
INNER JOIN dim_producto_207 AS p ON v.producto = p.producto
INNER JOIN dim_sucursal_207 AS s ON v.sucursal = s.sucursal
GROUP BY s.ciudad, p.categoria
ORDER BY s.ciudad, p.categoria;

SELECT SUM(importe) AS total
FROM hechos_ventas_207;