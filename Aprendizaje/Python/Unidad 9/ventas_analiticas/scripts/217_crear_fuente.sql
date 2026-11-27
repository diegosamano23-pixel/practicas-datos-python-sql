CREATE SCHEMA IF NOT EXISTS raw_dbt_diego;

CREATE TABLE IF NOT EXISTS raw_dbt_diego.ventas_fuente_217 (
    fila_id TEXT PRIMARY KEY,
    fecha_texto TEXT NOT NULL,
    producto_id_texto TEXT NOT NULL,
    categoria_texto TEXT NOT NULL,
    cantidad_texto TEXT NOT NULL,
    precio_texto TEXT NOT NULL
);

INSERT INTO raw_dbt_diego.ventas_fuente_217
    (fila_id, fecha_texto, producto_id_texto, categoria_texto, cantidad_texto, precio_texto)
VALUES
    ('F01', '2026-09-01', 'P01', 'papeleria', '2', '10.00'),
    ('F02', '2026-09-01', 'P02', 'papeleria', '3', '5.00'),
    ('F03', '2026-09-02', 'P01', 'papeleria', '1', '10.00'),
    ('F04', '2026-09-02', 'P03', 'oficina', '2', '20.00')
ON CONFLICT (fila_id) DO UPDATE SET
    fecha_texto = EXCLUDED.fecha_texto,
    producto_id_texto = EXCLUDED.producto_id_texto,
    categoria_texto = EXCLUDED.categoria_texto,
    cantidad_texto = EXCLUDED.cantidad_texto,
    precio_texto = EXCLUDED.precio_texto;