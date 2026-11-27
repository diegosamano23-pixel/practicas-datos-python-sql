-- Ejercicio 231. Datos del caso nuevo (preparados por el docente)
-- Ejecutar en pgAdmin, base northwind. Crea dos tablas en el esquema dbt_diego_dev con prefijo d231_.
-- Se puede volver a ejecutar: borra y crea las tablas de nuevo.

DROP TABLE IF EXISTS dbt_diego_dev.d231_fct_ventas;
DROP TABLE IF EXISTS dbt_diego_dev.d231_dim_menu;

-- Dimensión de productos del menú (SCD tipo 2): una fila por versión de precio
CREATE TABLE dbt_diego_dev.d231_dim_menu (
    producto_sk  TEXT PRIMARY KEY,
    producto_id  TEXT NOT NULL,
    nombre       TEXT NOT NULL,
    categoria    TEXT NOT NULL,
    precio       NUMERIC(10, 2) NOT NULL,
    valido_desde DATE NOT NULL,
    valido_hasta DATE NOT NULL
);

INSERT INTO dbt_diego_dev.d231_dim_menu VALUES
    ('CAF | 2026-12-01', 'CAF', 'Café americano', 'Bebidas',   30.00, '2026-12-01', '2026-12-03'),
    ('CAF | 2026-12-03', 'CAF', 'Café americano', 'Bebidas',   34.00, '2026-12-03', '9999-12-31'),
    ('PAN | 2026-12-01', 'PAN', 'Pan dulce',      'Panadería', 18.00, '2026-12-01', '9999-12-31'),
    ('SAN | 2026-12-01', 'SAN', 'Sándwich',       'Comida',    65.00, '2026-12-01', '9999-12-31');

-- Tabla de hechos: una fila por producto dentro de un ticket de una sucursal
CREATE TABLE dbt_diego_dev.d231_fct_ventas (
    sucursal        TEXT NOT NULL,
    ticket_id       TEXT NOT NULL,
    producto_id     TEXT NOT NULL,
    producto_sk     TEXT NOT NULL REFERENCES dbt_diego_dev.d231_dim_menu (producto_sk),
    fecha           DATE NOT NULL,
    cantidad        INTEGER NOT NULL,
    precio_unitario NUMERIC(10, 2) NOT NULL,
    importe         NUMERIC(12, 2) NOT NULL,
    PRIMARY KEY (sucursal, ticket_id, producto_id)
);

INSERT INTO dbt_diego_dev.d231_fct_ventas VALUES
    ('centro', 'T1', 'CAF', 'CAF | 2026-12-01', '2026-12-02', 2, 30.00,  60.00),
    ('centro', 'T1', 'PAN', 'PAN | 2026-12-01', '2026-12-02', 1, 18.00,  18.00),
    ('norte',  'T1', 'SAN', 'SAN | 2026-12-01', '2026-12-02', 1, 65.00,  65.00),
    ('norte',  'T2', 'CAF', 'CAF | 2026-12-01', '2026-12-02', 1, 30.00,  30.00),
    ('centro', 'T2', 'CAF', 'CAF | 2026-12-03', '2026-12-03', 3, 34.00, 102.00),
    ('centro', 'T2', 'PAN', 'PAN | 2026-12-01', '2026-12-03', 2, 18.00,  36.00),
    ('norte',  'T3', 'CAF', 'CAF | 2026-12-03', '2026-12-03', 1, 34.00,  34.00),
    ('norte',  'T3', 'SAN', 'SAN | 2026-12-01', '2026-12-03', 2, 65.00, 130.00);

-- Comprobación de la carga: debe dar 4 | 8
SELECT
    (SELECT COUNT(*) FROM dbt_diego_dev.d231_dim_menu)   AS versiones_menu,
    (SELECT COUNT(*) FROM dbt_diego_dev.d231_fct_ventas) AS lineas_venta;