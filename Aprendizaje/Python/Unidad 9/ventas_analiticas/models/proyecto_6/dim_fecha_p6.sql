{{ config(materialized='table') }}

WITH fechas AS (
    SELECT 
        generate_series(
            DATE '2026-11-01',
            DATE '2026-11-30',
            INTERVAL '1 day'
        )::DATE AS fecha
)
SELECT 
    fecha,
    EXTRACT(YEAR FROM fecha)::int AS anio,
    EXTRACT(MONTH FROM fecha)::int AS mes,
    EXTRACT(DAY FROM fecha)::int AS dia,
    EXTRACT(ISODOW FROM fecha)::int AS dia_semana
FROM fechas
ORDER BY fecha