-- PASO 1

CREATE TEMP TABLE dim_cliente_213 (
    cliente_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo TEXT NOT NULL,
    nombre TEXT NOT NULL,
    ciudad TEXT NOT NULL,
    valido_desde DATE NOT NULL,
    valido_hasta DATE NOT NULL,
    es_actual BOOLEAN NOT NULL
);

INSERT INTO dim_cliente_213 (codigo, nombre, ciudad, valido_desde, valido_hasta, es_actual)
VALUES
    ('C01', 'Ana', 'Puebla', '2026-01-01', '9999-12-31', true),
    ('C02', 'Luis', 'Cholula', '2026-01-01', '9999-12-31', true);

-- PASO 2
-- Política: La ciudad es (tipo 2), se conserva la ciudad anterior y la actual. 

UPDATE dim_cliente_213
SET valido_hasta = DATE '2026-09-01',
    es_actual = false
WHERE codigo = 'C01' AND es_actual;

INSERT INTO dim_cliente_213 (codigo, nombre, ciudad, valido_desde, valido_hasta, es_actual)
VALUES
    ('C01', 'Ana', 'Atlixco', '2026-09-01', '9999-12-31', true);

SELECT * FROM dim_cliente_213
ORDER BY codigo, valido_desde;

-- PASO 3

SELECT codigo, COUNT(*) AS total
FROM dim_cliente_213
WHERE es_actual = true
GROUP BY codigo
HAVING COUNT(*) > 1;

SELECT ciudad 
FROM dim_cliente_213
WHERE codigo = 'C01'
AND DATE '2026-05-20' >= valido_desde
AND DATE '2026-05-20' < valido_hasta;

SELECT ciudad 
FROM dim_cliente_213
WHERE codigo = 'C01'
AND DATE '2026-09-01' >= valido_desde
AND DATE '2026-09-01' < valido_hasta;