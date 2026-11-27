
-- PASO 1

CREATE TEMP TABLE dim_cliente_212 (
    cliente_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo TEXT NOT NULL UNIQUE,
    nombre TEXT NOT NULL,
    ciudad TEXT NOT NULL
);

INSERT INTO dim_cliente_212 (codigo, nombre, ciudad) 
VALUES 
    ('C01', 'Ana', 'Puebla'),
    ('C02', 'Luis', 'Cholula');

CREATE TEMP TABLE ventas_212 (
    pedido_id INTEGER PRIMARY KEY,
    cliente_key INTEGER NOT NULL REFERENCES dim_cliente_212 (cliente_key),
    importe NUMERIC(10, 2) NOT NULL
);

INSERT INTO ventas_212 (pedido_id, cliente_key, importe)
VALUES
    (901, 1, 300.00),
    (902, 2, 200.00),
    (903, 1, 100.00);

SELECT d.ciudad, SUM(v.importe) AS importe
FROM dim_cliente_212 AS d
INNER JOIN ventas_212 AS v ON d.cliente_key = v.cliente_key
GROUP BY d.ciudad
ORDER BY d.ciudad;

-- PASO 2
-- Política: la ciudad se sobreescribe (tipo 1); no se conserva la anterior

INSERT INTO dim_cliente_212 (codigo, nombre, ciudad)
VALUES
    ('C01', 'Ana', 'Atlixco'),
    ('C03', 'Eva', 'Puebla')
ON CONFLICT (codigo) DO UPDATE
SET nombre = EXCLUDED.nombre,
    ciudad = EXCLUDED.ciudad;

SELECT * FROM dim_cliente_212;

-- PASO 3
SELECT d.ciudad, SUM(v.importe) AS importe
FROM dim_cliente_212 AS d
INNER JOIN ventas_212 AS v ON d.cliente_key = v.cliente_key
GROUP BY d.ciudad
ORDER BY d.ciudad;

INSERT INTO dim_cliente_212 (codigo, nombre, ciudad)
VALUES
    ('C01', 'Ana', 'Atlixco'),
    ('C03', 'Eva', 'Puebla')
ON CONFLICT (codigo) DO UPDATE
SET nombre = EXCLUDED.nombre,
    ciudad = EXCLUDED.ciudad;

SELECT * FROM dim_cliente_212;