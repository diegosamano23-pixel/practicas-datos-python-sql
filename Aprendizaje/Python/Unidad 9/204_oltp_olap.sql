CREATE TEMP TABLE ventas_204 (
    venta_id INTEGER PRIMARY KEY,
    fecha DATE NOT NULL,
    sucursal TEXT NOT NULL,
    importe NUMERIC(10,2) NOT NULL
);

INSERT INTO ventas_204 (venta_id, fecha, sucursal, importe)
VALUES 
(1, '2026-10-03', 'Norte', 120.00), 
(2, '2026-10-03', 'Norte', 80.00),   
(3, '2026-10-04', 'Sur', 150.00),   
(4, '2026-11-02', 'Norte', 70.00),   
(5, '2026-11-03', 'Sur', 200.00);

SELECT * FROM ventas_204
WHERE venta_id = 3;

BEGIN;
INSERT INTO ventas_204 (venta_id, fecha, sucursal, importe)
VALUES (6, '2026-11-04', 'Sur', 50.00);
COMMIT;

SELECT * FROM ventas_204
WHERE venta_id = 6;

SELECT sucursal, SUM(importe) AS importe_total
FROM ventas_204
GROUP BY sucursal; 
