CREATE TABLE ventas(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    producto_id INTEGER NOT NULL REFERENCES productos(id),
    cantidad SMALLINT
);

ALTER TABLE ventas
ALTER COLUMN cantidad SET NOT NULL;

ALTER TABLE ventas
ADD CONSTRAINT cantidad_mayor_cero
CHECK (cantidad > 0);

INSERT INTO ventas(producto_id, cantidad)
VALUES  (1, 10);

INSERT INTO ventas(producto_id, cantidad)
VALUES  (1, 20);

INSERT INTO ventas(producto_id, cantidad)
VALUES  (2, 5);

/* Consulta de verificación: puede ejecutarse por separado. */
SELECT id, producto_id, cantidad
FROM ventas
ORDER BY id;

/* Prueba de CHECK: ejecutar por separado; se espera SQLSTATE 23514. */
INSERT INTO ventas(producto_id, cantidad)
VALUES  (2, 0);

/* Prueba de clave foránea: ejecutar por separado.
   El producto 10 no existe en la tabla usada en esta práctica.
   Se espera SQLSTATE 23503; la cantidad 1 cumple el CHECK. */
INSERT INTO ventas(producto_id, cantidad)
VALUES (10, 1);
