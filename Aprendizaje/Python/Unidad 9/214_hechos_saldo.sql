-- PASO 1

CREATE TEMP TABLE ventas_214 (
    venta_id INTEGER PRIMARY KEY,
    fecha DATE NOT NULL,
    producto_id TEXT NOT NULL,
    unidades_vendidas INTEGER NOT NULL
);

INSERT INTO ventas_214 (venta_id, fecha, producto_id, unidades_vendidas) 
VALUES
    (1, '2026-09-01', 'P01', 3),
    (2, '2026-09-01', 'P02', 2),
    (3, '2026-09-02', 'P01', 2),
    (4, '2026-09-02', 'P02', 1);

-- PASO 2

CREATE TEMP TABLE inventario_214 (
    fecha DATE,
    producto_id TEXT,
    unidades_disponibles INTEGER NOT NULL CHECK (unidades_disponibles >= 0),
    PRIMARY KEY (fecha, producto_id)
);

INSERT INTO inventario_214 (fecha, producto_id, unidades_disponibles)
VALUES
    (DATE '2026-09-01', 'P01', 10),
    (DATE '2026-09-01', 'P02', 5),
    (DATE '2026-09-02', 'P01', 8),
    (DATE '2026-09-02', 'P02', 9);

-- PASO 3

WITH ventas_diarias AS (
    SELECT
        fecha,
        SUM(unidades_vendidas) AS unidades_vendidas
    FROM ventas_214
    GROUP BY fecha
),
inventario_diario AS (
    SELECT
        fecha,
        SUM(unidades_disponibles) AS inventario_cierre
    FROM inventario_214
    GROUP BY fecha
)
SELECT
    v.fecha,
    v.unidades_vendidas,
    i.inventario_cierre
FROM ventas_diarias AS v
JOIN inventario_diario AS i
  ON i.fecha = v.fecha
ORDER BY v.fecha;

-- PASO 4

SELECT
    (SELECT SUM(unidades_vendidas)
     FROM ventas_214
     WHERE fecha IN (DATE '2026-09-01', DATE '2026-09-02')) AS total_vendido,
    (SELECT SUM(unidades_disponibles)
     FROM inventario_214
     WHERE fecha = DATE '2026-09-02') AS saldo_final_2_sep;