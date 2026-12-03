- Paso 1
    - Predicción:
        - Si elijo papelería espero ver por (pedido_clave):   
            - web|P202
            - web|P101
            - web|P103
            - tienda|P101
                - Porque todos estos contienen el producto A1 que pertenece a papelería.
    - Con consulta en SQL:
        | canal   | lineas   | pedidos   | ticket_promedio   |
        |:--------|:---------|:----------|:------------------|
        | tienda  | 1        | 1         | 40.00             |
        | web     | 3        | 3         | 61.67             |
    - Con puros totales:
        | lineas   | pedidos   | ticket_promedio   |
        |:---------|:----------|:------------------|
        | 4        | 4         | 56.25             |
    
    - Coincide con la tabla de Power BI, segmentando datos por Papelería.

- Paso 2
    - Predicción con segmentación de fecha de '2026-11-12' (producto_sk)
        - "A1 | 2026-11-12"
        - "C4 | 2026-11-01"
        - "A1 | 2026-11-12"
        - "B2 | 2026-11-01"

    - Con consulta en SQL:
    | canal   | lineas   | pedidos   | ticket_promedio   |
    |:--------|:---------|:----------|:------------------|
    | tienda  | 2        | 2         | 50.00             |
    | web     | 2        | 1         | 260.00            |
    - Con tabla de totales:
    | lineas   | pedidos   | ticket_promedio   |
    |:---------|:----------|:------------------|
    | 4        | 3         | 120.00            |

    - Coincide con la tabla de Power Bi, segmentando datos por fecha '2026-11-12'

- Paso 3
    - Con consulta en SQL:
    | canal   | lineas   | pedidos   | ticket_promedio   |
    |:--------|:---------|:----------|:------------------|
    | tienda  | 1        | 1         | 40.00             |
    | web     | 1        | 1         | 80.00             |
    - Totales
    | lineas   | pedidos   | ticket_promedio   |
    |:---------|:----------|:------------------|
    | 2        | 2         | 60.00             |

    - Coinciden los datos con la tabla de Power BI, segmentando datos por Papelería y por fecha '2026-11-12'