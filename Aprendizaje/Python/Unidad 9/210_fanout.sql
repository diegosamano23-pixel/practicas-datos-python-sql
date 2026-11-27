-- PASO 1

CREATE TEMP TABLE pedidos_210 (
    pedido_id INTEGER PRIMARY KEY,
    cliente TEXT NOT NULL,
    envio NUMERIC(10, 2) NOT NULL
);

INSERT INTO pedidos_210(pedido_id, cliente, envio)
VALUES
    (701, 'Ana', 50.00),
    (702, 'Luis', 30.00),
    (703, 'Ana', 40.00);

CREATE TEMP TABLE lineas_210 (
    pedido_id INTEGER REFERENCES pedidos_210 (pedido_id), 
    linea INTEGER,
    producto TEXT NOT NULL,
    importe NUMERIC(10, 2) NOT NULL,
    PRIMARY KEY(pedido_id, linea)
);

INSERT INTO lineas_210 (pedido_id, linea, producto, importe)
VALUES 
    (701, 1, 'Cuaderno', 70.00),
    (701, 2, 'Pluma', 24.00),
    (701, 3, 'Regla', 18.00),
    (702, 1, 'Mochila', 450.00),
    (703, 1, 'Pluma', 12.00),
    (703, 2, 'Cuaderno', 35.00);

SELECT COUNT(*) AS filas, SUM(envio) AS envio
FROM pedidos_210;

SELECT COUNT(*) AS filas, SUM(importe) AS importe
FROM lineas_210;

-- PASO 2 

SELECT COUNT(*) AS filas, SUM(p.envio) AS envio, SUM(l.importe) AS importe
FROM pedidos_210 AS p
INNER JOIN lineas_210 AS l ON p.pedido_id = l.pedido_id;

SELECT p.cliente, SUM(p.envio) AS envio
FROM pedidos_210 AS p
INNER JOIN lineas_210 AS l ON p.pedido_id = l.pedido_id
GROUP BY p.cliente;

-- PASO 3
-- PEDIDOS POR CLIENTE
WITH productos_pedido AS (
    SELECT pedido_id, COUNT(*) AS lineas, SUM(importe) AS importe
    FROM lineas_210
    GROUP BY pedido_id
)
SELECT p.cliente, COUNT(*) AS pedidos, SUM(p.envio) AS envio, SUM(pc.importe) AS importe
FROM pedidos_210 AS p
INNER JOIN productos_pedido AS pc ON p.pedido_id = pc.pedido_id
GROUP BY p.cliente
ORDER BY p.cliente;

-- TOTALES

WITH productos_pedido AS (
    SELECT pedido_id, COUNT(*) AS lineas, SUM(importe) AS importe
    FROM lineas_210
    GROUP BY pedido_id
)
SELECT COUNT(*) AS total_pedidos, SUM(p.envio) AS total_envio, SUM(pc.importe) AS total_importe
FROM pedidos_210 AS p
INNER JOIN productos_pedido AS pc ON p.pedido_id = pc.pedido_id;