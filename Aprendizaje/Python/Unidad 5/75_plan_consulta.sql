-- Consulta el plan
EXPLAIN
SELECT id, nombre, cantidad
FROM productos
WHERE nombre = 'Regla';

-- Mediciones reales para obtener la consulta
EXPLAIN ANALYZE
SELECT id, nombre, cantidad
FROM productos
WHERE nombre = 'Regla';
