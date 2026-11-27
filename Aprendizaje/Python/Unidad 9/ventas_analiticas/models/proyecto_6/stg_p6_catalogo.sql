SELECT
    producto_id,
    nombre,
    categoria,
    precio,
    valido_desde
FROM {{ ref('p6_catalogo_productos') }}