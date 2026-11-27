-- PASO 1
-- Preparación

CREATE TEMP TABLE ventas_226 AS
SELECT i AS fila_id,
       'P' || (i % 500) AS producto_id,
       DATE '2026-01-01' + (i % 365) AS fecha,
       ((i % 100) + 0.5)::NUMERIC(10, 2) AS importe
FROM generate_series(1, 200000) AS g(i);

ANALYZE ventas_226;

SELECT COUNT(*) AS filas FROM ventas_226;

SELECT COUNT(*) AS filas
FROM ventas_226
WHERE producto_id = 'P7';

-- PASO 2
EXPLAIN ANALYZE
SELECT fila_id, fecha, importe
FROM ventas_226
WHERE producto_id = 'P7';


-- PASO 3
CREATE INDEX idx_ventas_226_producto ON ventas_226 (producto_id);
ANALYZE ventas_226;

EXPLAIN ANALYZE
SELECT fila_id, fecha, importe
FROM ventas_226
WHERE producto_id = 'P7';

SELECT pg_size_pretty(pg_relation_size('idx_ventas_226_producto'));