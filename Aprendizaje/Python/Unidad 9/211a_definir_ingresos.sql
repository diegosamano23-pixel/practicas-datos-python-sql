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
    COUNT(*) AS filas, 
    SUM(bruto) AS total_bruto, 
    SUM(descuento) AS total_descuento, 
    SUM(impuesto) AS total_impuesto, 
    SUM(envio) AS total_envio
FROM pedidos_211;

-- PASO 2

SELECT 
    SUM(bruto) AS venta_bruta,
    SUM(bruto) - SUM(descuento) AS venta_neta,
    SUM(bruto) - SUM(descuento) + SUM(impuesto) + SUM(envio) AS total_cobrado
FROM pedidos_211;

-- PASO 3

-- Ficha para la tienda
-- Métrica: venta neta
-- Pregunta: ¿Cuánto se vendió de pedidos después de descuentos?
-- Fórmula venta_neta: SUM(bruto) - SUM(descuento)
-- Incluye: bruto y descuentos. No incluye: impuesto ni envio.
-- Grano: una fila por pedido.

-- Ficha para la tienda
-- Métrica: total cobrado
-- Pregunta: ¿Cuánto se cobró en total de los pedidos después de descuentos?
-- Fórmula total_cobrado: SUM(bruto) - SUM(descuento) + SUM(impuesto) + SUM(envio)
-- Incluye: bruto, impuestos, envío y descuentos.
-- Grano: una fila por pedido.

