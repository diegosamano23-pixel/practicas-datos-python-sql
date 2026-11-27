INSERT INTO raw_dbt_diego.ventas_fuente_217 (fila_id, fecha_texto, producto_id_texto, categoria_texto, cantidad_texto, precio_texto)
VALUES ('F06', '2026-09-03', 'P02', 'papeleria', '0', '5.00');

DELETE FROM raw_dbt_diego.ventas_fuente_217
WHERE fila_id = 'F06';