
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

UPDATE dim_cliente_213
SET valido_hasta = DATE '2026-09-01',
    es_actual = false
WHERE codigo = 'C01' AND es_actual;

INSERT INTO dim_cliente_213 (codigo, nombre, ciudad, valido_desde, valido_hasta, es_actual)
VALUES
    ('C01', 'Ana', 'Atlixco', '2026-09-01', '9999-12-31', true);

-- PASO 1
CREATE TEMP TABLE ventas_213b (
    venta_id INTEGER PRIMARY KEY,
    codigo TEXT NOT NULL,
    fecha_venta DATE NOT NULL,
    importe NUMERIC (10, 2) NOT NULL
);

INSERT INTO ventas_213b (venta_id, codigo, fecha_venta, importe) 
VALUES
    (901, 'C01', '2026-05-20', 300.00),
    (902, 'C02', '2026-05-20', 200.00),
    (903, 'C01', '2026-08-31', 100.00),
    (904, 'C01', '2026-09-01', 150.00);

-- PASO 2

SELECT v.venta_id, v.fecha_venta, d.cliente_key, d.ciudad, v.importe
FROM ventas_213b AS v
JOIN dim_cliente_213 AS d
  ON d.codigo = v.codigo
 AND v.fecha_venta >= d.valido_desde
 AND v.fecha_venta < d.valido_hasta
ORDER BY v.venta_id;

-- PASO 3
SELECT
    v.venta_id,
    COUNT(d.cliente_key) AS versiones_encontradas
FROM ventas_213b AS v
LEFT JOIN dim_cliente_213 AS d
  ON d.codigo = v.codigo
 AND v.fecha_venta >= d.valido_desde
 AND v.fecha_venta < d.valido_hasta
GROUP BY v.venta_id
HAVING COUNT(d.cliente_key) <> 1;

-- PASO 4
SELECT
    d.ciudad,
    SUM(v.importe) AS total_importe
FROM ventas_213b AS v
JOIN dim_cliente_213 AS d
  ON d.codigo = v.codigo
 AND v.fecha_venta >= d.valido_desde
 AND v.fecha_venta < d.valido_hasta
GROUP BY d.ciudad
ORDER BY d.ciudad;