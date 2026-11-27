-- PASO 1
CREATE TEMP TABLE dim_fecha_209 (
    fecha DATE PRIMARY KEY,
    anio INTEGER NOT NULL,
    mes INTEGER NOT NULL,
    dia INTEGER NOT NULL,
    dia_semana INTEGER NOT NULL,
    es_fin_de_semana BOOLEAN NOT NULL
);

INSERT INTO dim_fecha_209 (fecha, anio, mes, dia, dia_semana, es_fin_de_semana) 
SELECT
    dia::date,
    EXTRACT(YEAR FROM dia),
    EXTRACT(MONTH FROM dia),
    EXTRACT(DAY FROM dia),
    EXTRACT(ISODOW FROM dia),
    EXTRACT(ISODOW FROM dia) IN (6, 7)
FROM generate_series(DATE '2026-11-02', DATE '2026-11-08', INTERVAL '1 day') AS g(dia);

-- PASO 2
CREATE TEMP TABLE pedidos_209b (
    pedido_id INTEGER PRIMARY KEY,
    fecha_compra DATE NOT NULL REFERENCES dim_fecha_209 (fecha),
    fecha_entrega DATE NOT NULL REFERENCES dim_fecha_209 (fecha),
    importe NUMERIC(10, 2) NOT NULL
);

INSERT INTO pedidos_209b(pedido_id, fecha_compra, fecha_entrega, importe)
VALUES
    (601, '2026-11-02', '2026-11-04', 120.00),
    (602, '2026-11-03', '2026-11-07', 200.00),
    (603, '2026-11-05', '2026-11-08', 90.00),
    (604, '2026-11-07', '2026-11-07', 60.00);

-- PASO 3
SELECT p.pedido_id, dc.dia_semana AS dia_compra, de.dia_semana AS dia_entrega
FROM pedidos_209b AS p
INNER JOIN dim_fecha_209 AS dc ON p.fecha_compra = dc.fecha
INNER JOIN dim_fecha_209 AS de ON p.fecha_entrega = de.fecha
ORDER BY p.pedido_id;

SELECT d.es_fin_de_semana, SUM(p.importe) AS importe, COUNT(p.pedido_id) AS numero_pedidos
FROM pedidos_209b AS p
INNER JOIN dim_fecha_209 AS d ON p.fecha_compra = d.fecha
GROUP BY d.es_fin_de_semana
ORDER BY d.es_fin_de_semana;

SELECT d.es_fin_de_semana, SUM(p.importe) AS importe, COUNT(p.pedido_id) AS numero_pedidos
FROM pedidos_209b AS p
INNER JOIN dim_fecha_209 AS d ON p.fecha_entrega = d.fecha
GROUP BY d.es_fin_de_semana
ORDER BY d.es_fin_de_semana;

-- Error de alias
SELECT p.pedido_id, dc.dia_semana AS dia_compra, dc.dia_semana AS dia_entrega
FROM pedidos_209b AS p
INNER JOIN dim_fecha_209 AS dc ON p.fecha_compra = dc.fecha
INNER JOIN dim_fecha_209 AS dc ON p.fecha_entrega = dc.fecha
ORDER BY p.pedido_id;