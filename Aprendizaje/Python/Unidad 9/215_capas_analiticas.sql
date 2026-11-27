-- PASO 1
CREATE TEMP TABLE ventas_fuente_215(
    fila_id TEXT, 
    fecha_texto TEXT,
    producto_id_texto TEXT,
    categoria_texto TEXT,
    cantidad_texto TEXT, 
    precio_texto TEXT 
);

INSERT INTO ventas_fuente_215 (fila_id, fecha_texto, producto_id_texto, categoria_texto, cantidad_texto, precio_texto)
VALUES
    ('F01', '2026-09-01', 'P01', 'papeleria', '2', '10.00'),
    ('F02', '2026-09-01', 'P02', 'papeleria', '3', '5.00'),
    ('F03', '2026-09-02', 'P01', 'papeleria', '1', '10.00'),
    ('F04', '2026-09-02', 'P03', 'oficina', '2', '20.00');

-- PASO 2

CREATE TEMP TABLE stg_ventas_215 AS
SELECT 
    fila_id,
    fecha_texto::DATE AS fecha,
    BTRIM(producto_id_texto) AS producto_id,
    BTRIM(categoria_texto) AS categoria,
    NULLIF(BTRIM(cantidad_texto), '')::INTEGER AS cantidad,
    NULLIF(BTRIM(precio_texto), ''):: NUMERIC(10, 2) AS precio_unitario
FROM ventas_fuente_215;

-- PASO 3

CREATE TEMP TABLE int_ventas_215 AS
SELECT
    fila_id,
    fecha,
    producto_id,
    categoria,
    cantidad,
    precio_unitario,
    cantidad * precio_unitario AS importe
FROM stg_ventas_215;

-- PASO 4

CREATE TEMP TABLE mart_ventas_diarias_215 AS
SELECT
    fecha,
    categoria, 
    SUM(importe) AS importe_diario
FROM int_ventas_215
GROUP BY fecha, categoria
ORDER BY fecha, categoria;

SELECT * FROM mart_ventas_diarias_215;