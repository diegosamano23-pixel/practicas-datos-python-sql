CREATE TEMP TABLE inventario_191 (
    producto_id TEXT PRIMARY KEY,
    cantidad INTEGER NOT NULL
);

INSERT INTO inventario_191 (producto_id, cantidad)
VALUES ('A1', 2);

SELECT producto_id, cantidad
FROM inventario_191
ORDER BY producto_id;

INSERT INTO inventario_191 (producto_id, cantidad)
VALUES ('A1', 5), ('B2', 1)
ON CONFLICT (producto_id) DO UPDATE
SET cantidad=EXCLUDED.cantidad;

SELECT producto_id, cantidad
FROM inventario_191
ORDER BY producto_id;
