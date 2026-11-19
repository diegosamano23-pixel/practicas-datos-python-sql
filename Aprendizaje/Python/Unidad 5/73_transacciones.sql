-- Consultar tabla para ver datos iniciales
SELECT id, nombre, cantidad
FROM productos;

-- Para hacer rollback
BEGIN;

UPDATE productos
SET cantidad = cantidad + 1
WHERE id = 4;

SELECT id, nombre, cantidad
FROM productos
where id = 4;


ROLLBACK;

SELECT id, nombre, cantidad
FROM productos
WHERE id = 4;

-- Para hacer commit
BEGIN;

UPDATE productos
SET cantidad = cantidad + 1
WHERE id = 4;

SELECT id, nombre, cantidad
FROM productos
WHERE id = 4;

COMMIT;

SELECT id, nombre, cantidad
FROM productos
WHERE id = 4;
