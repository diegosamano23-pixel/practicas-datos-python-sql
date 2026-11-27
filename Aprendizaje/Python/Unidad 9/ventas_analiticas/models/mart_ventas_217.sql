SELECT
    fecha,
    categoria,
    SUM(importe) AS importe_diario
FROM {{ ref('int_ventas_217') }}
GROUP BY fecha, categoria