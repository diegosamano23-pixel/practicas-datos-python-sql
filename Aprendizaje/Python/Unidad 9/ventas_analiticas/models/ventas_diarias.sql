WITH ventas AS (
    SELECT
        DATE '2026-09-01' AS fecha,
        'papeleria'::TEXT AS categoria,
        2::INTEGER AS cantidad,
        10.00::NUMERIC(10, 2) AS precio_unitario

    UNION ALL

    SELECT DATE '2026-09-01', 'papeleria', 3, 5.00

    UNION ALL

    SELECT DATE '2026-09-02', 'papeleria', 1, 10.00

    UNION ALL

    SELECT DATE '2026-09-02', 'oficina', 2, 20.00
)
SELECT
    fecha,
    categoria,
    SUM(cantidad * precio_unitario) AS importe_diario
FROM ventas
GROUP BY fecha, categoria