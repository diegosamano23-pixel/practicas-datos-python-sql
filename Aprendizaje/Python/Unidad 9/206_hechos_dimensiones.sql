-- Paso 1. Clasificación de columnas

-- Granularidad: una fila representa una línea de un pedido de venta, 
-- identificada de forma única por (pedido_id, linea)

-- Clasificación de columnas en ventas_planas_206:
--   * pedido_id        -> Clave del hecho (parte de la PK compuesta)
--   * linea            -> Clave del hecho (parte de la PK compuesta)
--   * fecha            -> Dimensión / atributo de fecha
--   * sucursal         -> Dimensión / enlace a dim_sucursal_206
--   * ciudad           -> Atributo de sucursal (va en dimensión)
--   * producto         -> Dimensión / enlace a dim_producto_206
--   * categoria        -> Atributo de producto (va en dimensión)
--   * cantidad         -> Medida aditiva
--   * precio_unitario  -> Medida no aditiva (recalcular con SUM(importe) / SUM(cantidad))
--   * importe          -> Medida aditiva (calculada como cantidad * precio_unitario)
--
-- En existencias_cierre_206:
--   * fecha, sucursal  -> Clave primaria compuesta
--   * existencias      -> Medida semiaditiva (aditiva entre sucursales en una fecha, no en el tiempo)


-- Paso 2
CREATE TEMP TABLE ventas_planas_206 (
    pedido_id INTEGER NOT NULL,
    linea INTEGER NOT NULL,
    fecha DATE NOT NULL,
    sucursal TEXT NOT NULL,
    ciudad TEXT NOT NULL,
    producto TEXT NOT NULL,
    categoria TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    precio_unitario NUMERIC(10, 2) NOT NULL,
    PRIMARY KEY (pedido_id, linea)
);

INSERT INTO ventas_planas_206 (
    pedido_id, linea, fecha, sucursal, ciudad, producto, categoria, cantidad, precio_unitario
)
VALUES
    (201, 1, '2026-11-02', 'Centro', 'Puebla',  'Cuaderno', 'Papelería', 4, 35.00),
    (201, 2, '2026-11-02', 'Centro', 'Puebla',  'Pluma',    'Escritura', 10, 12.00),
    (202, 1, '2026-11-02', 'Norte',  'Cholula', 'Pluma',    'Escritura', 2, 12.00),
    (202, 2, '2026-11-02', 'Norte',  'Cholula', 'Mochila',  'Mochilas',  1, 450.00),
    (203, 1, '2026-11-03', 'Centro', 'Puebla',  'Cuaderno', 'Papelería', 1, 35.00),
    (204, 1, '2026-11-03', 'Norte',  'Cholula', 'Pluma',    'Escritura', 5, 10.00);

CREATE TEMP TABLE dim_producto_206 AS 
SELECT DISTINCT producto, categoria
FROM ventas_planas_206;

CREATE TEMP TABLE dim_sucursal_206 AS
SELECT DISTINCT sucursal, ciudad 
FROM ventas_planas_206;

SELECT producto, COUNT(*)
FROM dim_producto_206
GROUP BY producto
HAVING COUNT(*) > 1;

SELECT sucursal, COUNT(*)
FROM dim_sucursal_206
GROUP BY sucursal
HAVING COUNT(*) > 1;

-- Paso 3

CREATE TEMP TABLE hechos_ventas_206 AS
SELECT
    pedido_id,
    linea,
    fecha,
    sucursal,
    producto,
    cantidad,
    precio_unitario,
    (cantidad * precio_unitario):: NUMERIC(10, 2) AS importe
FROM ventas_planas_206;

SELECT
    (SELECT COUNT(*) FROM ventas_planas_206) AS filas_plana,
    (SELECT COUNT(*) FROM hechos_ventas_206) AS filas_hechos,
    (SELECT SUM(cantidad * precio_unitario) FROM ventas_planas_206) AS importe_plana,
    (SELECT SUM(importe) FROM hechos_ventas_206) AS importe_hechos;

-- Paso 4
-- 4.1 Medida aditiva: importe por categoría

SELECT
    dp.categoria,
    SUM(hv.importe) AS importe_total
FROM hechos_ventas_206 AS hv
INNER JOIN dim_producto_206 AS dp
    ON hv.producto = dp.producto
GROUP BY dp.categoria
ORDER BY dp.categoria;

-- 4.2 Medida no aditiva: precio de 'Pluma'
SELECT
    SUM(precio_unitario) AS suma_precios_unitarios,
    ROUND(AVG(precio_unitario), 2) AS promedio_simple_precio,
    ROUND(1.0 * SUM(importe) / SUM(cantidad), 2) AS precio_promedio_ponderado
FROM hechos_ventas_206
WHERE producto = 'Pluma';

-- 4.3 Ticket promedio (por pedido)
SELECT
    ROUND(AVG(importe), 2) AS promedio_por_linea,
    ROUND(SUM(importe) / COUNT(DISTINCT pedido_id), 2) AS ticket_promedio_pedido
FROM hechos_ventas_206;

-- Paso 5

CREATE TEMP TABLE existencias_cierre_206 (
    fecha DATE NOT NULL,
    sucursal TEXT NOT NULL,
    existencias INTEGER NOT NULL,
    PRIMARY KEY (fecha, sucursal)
);

INSERT INTO existencias_cierre_206 (fecha, sucursal, existencias)
VALUES
    ('2026-11-02', 'Centro', 30),
    ('2026-11-02', 'Norte',  23),
    ('2026-11-03', 'Centro', 30),
    ('2026-11-03', 'Norte',  18);

-- 5.2 Existencias totales por fecha (válido: 53 el 2026-11-02 y 48 el 2026-11-03)
SELECT fecha, SUM(existencias) AS existencias_totales
FROM existencias_cierre_206
GROUP BY fecha
ORDER BY fecha;

-- 5.3 Suma de todas las filas sin agrupar (engañoso en el tiempo: 101)
SELECT SUM(existencias) AS suma_total_sin_agrupar
FROM existencias_cierre_206;

-- 5.4 Existencias en el cierre más reciente (48 plumas el 2026-11-03)
SELECT fecha, SUM(existencias) AS existencias_cierre_reciente
FROM existencias_cierre_206
WHERE fecha = (SELECT MAX(fecha) FROM existencias_cierre_206)
GROUP BY fecha;