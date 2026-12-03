- Paso 1
    | canal     | Líneas   | Pedidos   |
    |:----------|:---------|:----------|
    | web       | 5        | 3         |
    | sin_canal | 1        | 1         |
    | tienda    | 3        | 3         |
    Total       | 9        | 6         |

    - En este caso el total de Pedidos no suma lo mismo que sus filas, porque el pedido_id 'P101' se repite para el origen de api_pedidos y archivo sucursal. 

- Paso 2
    | canal     | Líneas   | Pedidos   | Ticket promedio   |
    |:----------|:---------|:----------|:------------------|
    | sin_canal | 1        | 1         | 1,000.00          |
    | web       | 5        | 3         | 125.67            |
    | tienda    | 3        | 3         | 213.33            |
    |Total      |  9       | 7         | 288.14            |

- Paso 3
    - Consulta SQL (por canal)
        | canal     | filas   | pedidos_distintos   | pedido_clave   | ticket_promedio   |
        |:----------|:--------|:--------------------|:---------------|:------------------|
        | sin_canal | 1       | 1                   | 1              | 1000.00           |
        | tienda    | 3       | 3                   | 3              | 213.33            |
        | web       | 5       | 3                   | 3              | 125.67            |
    
    - Consulta SQL (total)
        | filas   | pedidos_distintos   | pedido_clave   | ticket_promedio   |
        |:--------|:--------------------|:---------------|:------------------|
        | 9       | 6                   | 7              | 288.14            |

    - Coincide con Power BI. 

