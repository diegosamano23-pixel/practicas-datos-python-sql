ALTER TABLE productos
ALTER COLUMN nombre SET NOT NULL,
ALTER COLUMN cantidad SET NOT NULL,
ALTER COLUMN precio SET NOT NULL;

/* Ejecutar después */

INSERT INTO productos(nombre, cantidad, precio)
VALUES (NULL, 1, 10);


/* Función Check */

ALTER TABLE productos
ADD CONSTRAINT cantidad_no_negativa
CHECK (cantidad >= 0);

ALTER TABLE productos
ADD CONSTRAINT precio_mayor_cero
CHECK (precio > 0);

INSERT INTO productos(nombre, cantidad, precio)
VALUES ('Goma', -1, 10);

INSERT INTO productos(nombre, cantidad, precio)
VALUES ('Goma', 0, 0);

INSERT INTO productos(nombre, cantidad, precio)
VALUES ('Goma', 0, 10);
