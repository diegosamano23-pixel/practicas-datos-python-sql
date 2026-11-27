-- PASO 2

INSERT INTO raw_dbt_diego.ventas_fuente_217 (fila_id, fecha_texto, producto_id_texto, categoria_texto, cantidad_texto, precio_texto)
VALUES ('F05', '2026-09-03', 'P01', 'oficina', '1', '10.00');

-- PASO 3

DELETE FROM raw_dbt_diego.ventas_fuente_217 
WHERE fila_id = 'F05';