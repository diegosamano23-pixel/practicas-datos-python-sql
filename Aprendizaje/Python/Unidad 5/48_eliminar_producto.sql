INSERT INTO productos(nombre, cantidad, precio)
VALUES ('Producto Temporal', 1, 1);

SELECT * FROM productos;

DELETE FROM productos WHERE id = 9;

SELECT * FROM productos WHERE id = 9;
