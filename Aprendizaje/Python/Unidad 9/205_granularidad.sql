-- Una linea representa un producto en un pedido, identificada por pedido_id y por la línea del pedido.

CREATE TEMP TABLE lineas_crudas_205(
    pedido_id INTEGER NOT NULL,
    linea INTEGER NOT NULL,
    producto TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    precio NUMERIC(10, 2) NOT NULL
);

INSERT INTO lineas_crudas_205 (pedido_id, linea, producto, cantidad, precio)
VALUES 
    (101, 1, 'Cuaderno', 2, 35.00),
    (101, 2, 'Pluma', 3, 12.00),
    (102, 1, 'Mochila', 1, 450.00),
    (103, 1, 'Pluma', 10, 12.00),
    (103, 2, 'Cuaderno', 1, 35.00),
    (103, 3, 'Regla', 2, 18.00),
    (103, 2, 'Cuaderno', 1, 35.00);

-- pedido_id no identifica la fila: los pedidos 101 y 103 tienen más de 1 fila.
SELECT pedido_id, COUNT(*) AS filas
FROM lineas_crudas_205
GROUP BY pedido_id
HAVING COUNT(*) > 1;


SELECT pedido_id, linea, COUNT(*) AS filas
FROM lineas_crudas_205
GROUP BY pedido_id, linea
HAVING COUNT(*) > 1;

CREATE TEMP TABLE lineas_205 (
    pedido_id INTEGER NOT NULL,
    linea INTEGER NOT NULL,
    producto TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    precio NUMERIC(10, 2) NOT NULL,
    PRIMARY KEY(pedido_id, linea)    
);

INSERT INTO lineas_205 (pedido_id, linea, producto, cantidad, precio)
VALUES 
    (101, 1, 'Cuaderno', 2, 35.00),
    (101, 2, 'Pluma', 3, 12.00),
    (102, 1, 'Mochila', 1, 450.00),
    (103, 1, 'Pluma', 10, 12.00),
    (103, 2, 'Cuaderno', 1, 35.00),
    (103, 3, 'Regla', 2, 18.00);

INSERT INTO lineas_205 (pedido_id, linea, producto, cantidad, precio)
VALUES 
    (103, 2, 'Cuaderno', 1, 35.00);

SELECT pedido_id, SUM(cantidad * precio) AS importe_total
FROM lineas_crudas_205
GROUP BY pedido_id;

SELECT pedido_id, SUM(cantidad * precio) AS importe_total
FROM lineas_205
GROUP BY pedido_id;

INSERT INTO lineas_205 (pedido_id, linea, producto, cantidad, precio)
VALUES 
    (103, 2, 'Pluma', 1, 12.00);