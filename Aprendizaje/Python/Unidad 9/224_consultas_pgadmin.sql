-- PASO 1

SELECT COUNT(*) AS filas, SUM(importe) AS importe 
FROM dbt_diego_dev.fct_ventas_incremental_224;

-- PASO 2

INSERT INTO raw_dbt_diego.ventas_fuente_217
VALUES ('F08', '2026-09-04', 'P01', 'papeleria', '4', '10.00');

UPDATE raw_dbt_diego.ventas_fuente_217 SET cantidad_texto = '3' WHERE fila_id = 'F04';

SELECT * FROM raw_dbt_diego.ventas_fuente_217;

SELECT COUNT(*) AS filas, SUM(importe) AS importe 
FROM dbt_diego_dev.fct_ventas_incremental_224;

-- Resultado de las consultas con la cantidad de 3 en F04: 5 | 145.00 y 5 | 145.00 con --full-refresh

DELETE FROM raw_dbt_diego.ventas_fuente_217 WHERE fila_id = 'F08';

UPDATE raw_dbt_diego.ventas_fuente_217 SET cantidad_texto = '2' WHERE fila_id = 'F04';

SELECT COUNT(*) AS filas, SUM(importe) AS importe 
FROM dbt_diego_dev.fct_ventas_incremental_224;



