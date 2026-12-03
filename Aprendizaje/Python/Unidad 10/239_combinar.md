- Paso 1.
    - Filas de 239_caja_centro
        | folio   | fecha      | sucursal   | producto_id   | cantidad   | importe   |
        |:--------|:-----------|:-----------|:--------------|:-----------|:----------|
        | F-001   | 01/12/2026 | centro     | 0101          | 2          | 80        |
        | F-001   | 01/12/2026 | centro     | 0204          | 3          | 36        |
        | F-003   | 02/12/2026 | centro     | 0101          | 3          | 120       |
        | F-005   | 03/12/2026 | centro     | 0310          | 1          | 180       |
        | F-007   | 04/12/2026 | centro     | 0204          | 5          | 60        |
        | F-007   | 04/12/2026 | centro     | 0101          | 1          | 40        |
    
    - Filas de 239_caja_norte
        | folio   | fecha      | sucursal   | producto_id   | cantidad   | importe   |
        |:--------|:-----------|:-----------|:--------------|:-----------|:----------|
        | F-002   | 01/12/2026 | norte      | 0310          | 1          | 180       |
        | F-004   | 02/12/2026 | norte      | 0412          | 1          | 250       |
        | F-004   | 02/12/2026 | norte      | 0204          | 2          | 24        |
        | F-006   | 03/12/2026 | norte      | 0101          | 1          | 40        |

    - Filas combinadas en ventas_semana
        | folio   | fecha      | sucursal   | producto_id   | cantidad   | importe   |
        |:--------|:-----------|:-----------|:--------------|:-----------|:----------|
        | F-001   | 01/12/2026 | centro     | 0101          | 2          | 80        |
        | F-001   | 01/12/2026 | centro     | 0204          | 3          | 36        |
        | F-003   | 02/12/2026 | centro     | 0101          | 3          | 120       |
        | F-005   | 03/12/2026 | centro     | 0310          | 1          | 180       |
        | F-007   | 04/12/2026 | centro     | 0204          | 5          | 60        |
        | F-007   | 04/12/2026 | centro     | 0101          | 1          | 40        |
        | F-002   | 01/12/2026 | norte      | 0310          | 1          | 180       |
        | F-004   | 02/12/2026 | norte      | 0412          | 1          | 250       |
        | F-004   | 02/12/2026 | norte      | 0204          | 2          | 24        |
        | F-006   | 03/12/2026 | norte      | 0101          | 1          | 40        |
        
- Paso 2.
    - Aviso: "La selección coincide con 10 de 10 filas de la primera tabla"

    - Tabla después de combinar:
    | folio   | fecha      | sucursal   | producto_id   | cantidad   | importe   | 239_catalogo.categoria   |
    |:--------|:-----------|:-----------|:--------------|:-----------|:----------|:-------------------------|
    | F-001   | 01/12/2026 | centro     | 0101          | 2          | 80        | Papelería                |
    | F-003   | 02/12/2026 | centro     | 0101          | 3          | 120       | Papelería                |
    | F-007   | 04/12/2026 | centro     | 0101          | 1          | 40        | Papelería                |
    | F-001   | 01/12/2026 | centro     | 0204          | 3          | 36        | Escritura                |
    | F-001   | 01/12/2026 | centro     | 0204          | 3          | 36        | Papelería                |
    | F-007   | 04/12/2026 | centro     | 0204          | 5          | 60        | Escritura                |
    | F-007   | 04/12/2026 | centro     | 0204          | 5          | 60        | Papelería                |
    | F-005   | 03/12/2026 | centro     | 0310          | 1          | 180       | Electrónica              |
    | F-002   | 01/12/2026 | norte      | 0310          | 1          | 180       | Electrónica              |
    | F-006   | 03/12/2026 | norte      | 0101          | 1          | 40        | Papelería                |
    | F-004   | 02/12/2026 | norte      | 0412          | 1          | 250       | Mochilas                 |
    | F-004   | 02/12/2026 | norte      | 0204          | 2          | 24        | Escritura                |
    | F-004   | 02/12/2026 | norte      | 0204          | 2          | 24        | Papelería                |

    - Hay 13 filas. En la caja hay 10 filas. Hay una diferencia de 3 filas
    - Total de importe: 1130. Hay una diferencia de 120.

- Paso 3.
    - Folios duplicados:
        - F-001 -> Escritura y Papelería
        - F-007 -> Escritura y Papelería
        - F-004 -> Escritura y Papelería
    - Causa: está duplicada el producto_id '0204' Pluma en la tabla de 239_catalogo.

    - Se quitó el duplicado en la consulta de catálogo y se quedó la categoría de Escritura.
    - Filas finales: 10
    - Total final: 1010.00