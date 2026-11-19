SELECT id, nombre, cantidad
FROM productos
WHERE nombre = 'Regla';

CREATE INDEX idx_productos_nombre
ON productos(nombre);

SELECT id, nombre, cantidad
FROM productos
WHERE nombre = 'Regla';

-- Comprobar que esté el index
SELECT indexname, indexdef
FROM pg_indexes
WHERE schemaname= 'public'
AND tablename = 'productos'
ORDER BY indexname ASC;
