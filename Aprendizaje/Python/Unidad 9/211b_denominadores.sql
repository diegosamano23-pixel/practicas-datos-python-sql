-- PASO 1

CREATE TEMP TABLE pedidos_211 (
    pedido_id INTEGER PRIMARY KEY,
    cliente TEXT NOT NULL,
    bruto NUMERIC (10,2) NOT NULL,
    descuento NUMERIC (10,2) NOT NULL,
    impuesto NUMERIC (10,2) NOT NULL,
    envio NUMERIC (10,2) NOT NULL
);

INSERT INTO pedidos_211(pedido_id, cliente, bruto, descuento, impuesto, envio)
VALUES
    (801, 'Ana', 200.00, 20.00, 28.80, 50.00),
    (802, 'Luis', 500.00, 0.00, 80.00, 0.00),
    (803, 'Ana', 100.00, 10.00, 14.40, 50.00),
    (804, 'Eva', 300.00, 30.00, 43.20, 50.00);

SELECT 
    SUM(bruto) - SUM(descuento) AS total_neto,
    COUNT(DISTINCT pedido_id) AS pedidos,
    COUNT(DISTINCT cliente) AS clientes
FROM pedidos_211;

-- PASO 2

-- Métrica: ticket promedio
-- Pregunta: ¿cuánto vale una compra típica?
-- Fórmula: (SUM(bruto) - SUM(descuento)) / COUNT(DISTINCT pedido_id)
-- Denominador: cantidad de pedidos distintos.
-- Incluye: bruto, descuentos. No incluye: impuestos, envio.
-- Grano: una fila por compra.

SELECT
    ROUND((SUM(bruto) - SUM(descuento)) / COUNT(DISTINCT cliente), 2) AS venta_por_cliente,
    ROUND((SUM(bruto) - SUM(descuento)) / COUNT(DISTINCT pedido_id), 2) AS ticket_promedio
FROM pedidos_211;

-- PASO 3
SELECT
    cliente,
    COUNT(DISTINCT pedido_id) AS pedidos,
    SUM(bruto) - SUM(descuento) AS venta_neta,
    ROUND((SUM(bruto) - SUM(descuento)) / COUNT(DISTINCT pedido_id), 2) AS ticket_promedio
FROM pedidos_211
GROUP BY cliente
ORDER BY cliente;