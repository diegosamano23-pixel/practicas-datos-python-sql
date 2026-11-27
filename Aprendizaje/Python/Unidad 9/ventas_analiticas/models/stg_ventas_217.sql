SELECT
    fila_id,
    NULLIF(BTRIM(fecha_texto), '')::DATE AS fecha,
    BTRIM(producto_id_texto) AS producto_id,
    LOWER(BTRIM(categoria_texto)) AS categoria,
    NULLIF(BTRIM(cantidad_texto), '')::INTEGER AS cantidad,
    NULLIF(BTRIM(precio_texto), '')::NUMERIC(10, 2) AS precio_unitario
FROM {{ source('ventas_operativas', 'ventas_fuente_217') }}