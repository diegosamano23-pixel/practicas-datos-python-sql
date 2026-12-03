
1. Paso 1
    - Resultado de la tabla dinámica:
    | Etiquetas de fila   | Cuenta de canal   | Suma de importe_bruto   |
    |:--------------------|:------------------|:------------------------|
    | sin_canal           | 1                 | 1000.00                 |
    | tienda              | 2                 | 580.00                  |
    | web                 | 5                 | 377.00                  |
    | Total general       | 8                 | 1957.00                 |

    - Resultado consulta pgAdmin:
    | canal     | cuenta_de_filas   | suma_importe_bruto   |
    |:----------|:------------------|:---------------------|
    | web       | 5                 | 377.00               |
    | sin_canal | 1                 | 1000.00              |
    | tienda    | 3                 | 640.00               |

2. Paso 2
    - Comparación:
    | Canal     | filas_excel   | filas_SQL   | Importe_excel   | Importe_SQL   | Diferencia   |
    |:----------|:--------------|:------------|:----------------|:--------------|:-------------|
    | sin_canal | 1             | 1           | 1000            | 1000          | 0            |
    | tienda    | 2             | 3           | 580             | 640           | 60           |
    | web       | 5             | 5           | 377             | 377           | 0            |

3. Paso 3
    - Líneas de detalle de 'tienda' en SQL:
    | origen           | pedido_id   | producto_id   | importe_bruto   |
    |:-----------------|:------------|:--------------|:----------------|
    | archivo_sucursal | P201        | C4            | 540.00          |
    | archivo_sucursal | P101        | A1            | 40.00           |
    | archivo_sucursal | P203        | B2            | 60.00           |

    - Líneas de detalle de 'tienda' en Excel:
    | origen           | pedido_id   | producto_id   | Suma de importe_bruto   |
    |:-----------------|:------------|:--------------|:------------------------|
    | archivo_sucursal | P101        | A1            | 40.00                   |
    | nan              | P201        | C4            | 540.00                  |
    | Total general    | nan         | nan           | 580.00                  |

    - En excel hace falta la línea del pedido_id 'P203'. 
    | origen           | pedido_id   | producto_id   | importe_bruto   |
    | archivo_sucursal | P203        | B2            | 60.00           |

    - Esa línea explica los 60.00 de la diferencia que se encontró en el paso 2.
    - Tomo como fuente de verdad la tabla de SQL, ya que esa tabla se cargó automáticamente con los datos procesados
    por el pipeline, mientras que el excel tiene los datos ingresados a mano. 
