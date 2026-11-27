CREATE TEMP TABLE dim_producto_208 (
    producto_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sku TEXT NOT NULL UNIQUE,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL
);

INSERT INTO dim_producto_208 (sku, nombre, categoria)
VALUES
    ('CUA-01', 'Cuaderno', 'Papelería'),
    ('PLU-01', 'Pluma', 'Escritura'),
    ('MOC-01', 'Mochila', 'Mochilas');

SELECT * FROM dim_producto_208;

INSERT INTO dim_producto_208 (sku, nombre, categoria)
VALUES ('PLU-01', 'Pluma negra', 'Escritura');

CREATE TEMP TABLE ventas_origen_208 (
    pedido_id INTEGER NOT NULL,
    linea INTEGER NOT NULL,
    sku TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    importe NUMERIC(10, 2) NOT NULL,
    PRIMARY KEY (pedido_id, linea)
);

INSERT INTO ventas_origen_208 (pedido_id, linea, sku, cantidad, importe)
VALUES
    (401, 1, 'CUA-01', 3, 105.00),
    (401, 2, 'PLU-01', 4, 48.00),
    (402, 1, 'MOC-01', 1, 450.00),
    (403, 1, 'PLU-01', 2, 24.00);

CREATE TEMP TABLE hechos_ventas_208 (
    pedido_id INTEGER NOT NULL,
    linea INTEGER NOT NULL,
    producto_key INTEGER NOT NULL REFERENCES dim_producto_208(producto_key),
    cantidad INTEGER NOT NULL,
    importe NUMERIC(10,2) NOT NULL,
    PRIMARY KEY(pedido_id, linea)
);

INSERT INTO hechos_ventas_208 (pedido_id, linea, producto_key, cantidad, importe)
SELECT o.pedido_id, o.linea, p.producto_key, o.cantidad, o.importe
FROM ventas_origen_208 AS o 
INNER JOIN dim_producto_208 AS p ON o.sku = p.sku;

SELECT * FROM hechos_ventas_208;

SELECT SUM(importe) AS total_importe
FROM hechos_ventas_208;

SELECT SUM(importe) AS total_importe
FROM ventas_origen_208;

SELECT COUNT(*) AS filas_totales
FROM hechos_ventas_208;

SELECT COUNT(*) AS filas_totales
FROM ventas_origen_208;

SELECT d.sku, d.nombre, SUM(h.importe) AS importe 
FROM dim_producto_208 AS d
INNER JOIN hechos_ventas_208 AS h ON d.producto_key = h.producto_key 
GROUP BY d.sku, d.nombre
ORDER BY d.sku, d.nombre;