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

SELECT * FROM dim_fecha_209;

-- PASO 2
CREATE TEMP TABLE ventas_209 (
    pedido_id INTEGER PRIMARY KEY,
    fecha_compra DATE NOT NULL REFERENCES dim_fecha_209 (fecha),
    importe NUMERIC(10,2) NOT NULL
);

INSERT INTO ventas_209 (pedido_id, fecha_compra, importe)
VALUES
    (501, '2026-11-02', 120.00),
    (502, '2026-11-02', 80.00),
    (503, '2026-11-04', 150.00),
    (504, '2026-11-07', 180.00),
    (505, '2026-11-07', 70.00);

INSERT INTO ventas_209 (pedido_id, fecha_compra, importe)
VALUES
    (506, '2026-11-10', 90.00);

-- PASO 3
SELECT d.dia, COALESCE(SUM(v.importe), 0) AS importe
FROM dim_fecha_209 AS d
LEFT JOIN ventas_209 AS v ON d.fecha = v.fecha_compra
GROUP BY d.fecha
ORDER BY d.fecha;

SELECT d.es_fin_de_semana, COALESCE(SUM(v.importe)) AS importe, COUNT(v.*) AS ventas
FROM dim_fecha_209 AS d
LEFT JOIN ventas_209 AS v ON d.fecha = v.fecha_compra
GROUP BY d.es_fin_de_semana
ORDER BY d.es_fin_de_semana;