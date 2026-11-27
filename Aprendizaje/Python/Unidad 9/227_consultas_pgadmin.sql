-- PASO 1

CREATE SCHEMA lab_227;
CREATE TABLE lab_227.ventas_raw (
    venta_id INTEGER PRIMARY KEY,
    producto_id TEXT,
    importe NUMERIC (10, 2)
);

INSERT INTO lab_227.ventas_raw 
VALUES 
    (1, 'P01', 20.00),
    (2, 'P02', 15.00),
    (3, 'P01', 10.00);

CREATE TABLE lab_227.mart_ventas (
    producto_id TEXT,
    importe_total NUMERIC (10, 2)
);

CREATE ROLE transformador_227 NOLOGIN;
GRANT USAGE ON SCHEMA lab_227 TO transformador_227;
GRANT SELECT ON TABLE  lab_227.ventas_raw TO transformador_227;
GRANT SELECT, INSERT, DELETE ON TABLE lab_227.mart_ventas TO transformador_227;
CREATE ROLE lector_227 NOLOGIN;
GRANT USAGE ON SCHEMA lab_227 TO lector_227;
GRANT SELECT ON TABLE lab_227.mart_ventas TO lector_227;

-- PASO 2

-- Bloque 1

SET ROLE transformador_227;

INSERT INTO lab_227.mart_ventas 
SELECT producto_id, SUM(importe) FROM lab_227.ventas_raw 
GROUP BY producto_id;

-- Bloque 2

DROP TABLE lab_227.mart_ventas;

-- Bloque 3

RESET ROLE;

-- PASO 3

SET ROLE lector_227;

-- Bloque 1
SELECT * FROM lab_227.mart_ventas;

-- Bloque 2
SELECT * FROM lab_227.ventas_raw;

-- Bloque 3
RESET ROLE;


-- LIMPIEZA FINAL

DROP SCHEMA lab_227 CASCADE;

DROP ROLE transformador_227;

DROP ROLE lector_227;