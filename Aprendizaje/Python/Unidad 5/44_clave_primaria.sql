ALTER TABLE productos
ADD COLUMN id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY;

SELECT * FROM productos
ORDER BY id ASC;

/* Ejecutar después */

INSERT INTO productos (nombre, cantidad, precio)
VALUES ('Regla', 6, 15);

SELECT * FROM productos
ORDER BY id;
