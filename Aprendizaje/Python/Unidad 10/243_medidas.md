- Paso 1
    - Importe con iva por canal:
        - Total: $2339.72
            - sin canal: $1160.00
            - tienda: $742.40
            - web: $437.32
            
- Paso 2
    - Con Power BI
        | canal     | Ventas   | Unidades   | Precio medio   | Promedio de precio_unitario   |
        |:----------|:---------|:-----------|:---------------|:------------------------------|
        | sin_canal | 1000     | 4          | 250            | 250                           |
        | tienda    | 640      | 9          | 71.11          | 77.33                         |
        | web       | 377      | 7          | 53.85714286    | 60.4                          |
        | Total     | 2017     | 20         | 100.85         | 87.11                         |

    - Con consulta en SQL.
        | canal     | suma_importe_bruto   | suma_cantidad   | precio_medio   | promedio_precio_unitario   |
        |:----------|:---------------------|:----------------|:---------------|:---------------------------|
        | web       | 377.00               | 7               | 53.86          | 60.40                      |
        | sin_canal | 1000.00              | 4               | 250.00         | 250.00                     |
        | tienda    | 640.00               | 9               | 71.11          | 77.33                      |
        | Total     | 2017                 | 20              | 100.85         | 87.11                      |

    - En web, no coinciden el precio medio y el promedio de precio unitario porque lo que hace el precio medio es dividir la suma del importe bruto sobre la suma de cantidad,
    lo que hace el promedio de precio unitario es tomar el promedio de los precios, sin haber multiplicado antes por la cantidad.

    - El que responde a la pregunta de «¿a cuánto vendimos cada unidad en web?» es la columna de precio medio. 
    