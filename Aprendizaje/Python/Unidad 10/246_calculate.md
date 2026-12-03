- Paso 1
    - Predicción para ventas en el canal web.
        - En cada fila, en la tabla de Power BI mostrará el total de 377.00 para cada fila, sin importar en qué fila se encuentre. 
    | canal   | lineas   | pedidos   | ticket_promedio   |
    |:--------|:---------|:----------|:------------------|
    | web     | 5        | 3         | 125.67            |
    Total: 377.00
    - Desglose de filas (por producto_sk):
        - "A1 | 2026-11-01"
        - "B2 | 2026-11-01"
        - "A1 | 2026-11-01"
        - "A1 | 2026-11-12"
        - "C4 | 2026-11-01"
    - Esto porque web tiene 3 pedidos distintos, y un total de 5 líneas de venta. 
    El ticket promedio en este caso sí es el real para web, ya que utiliza TODOS los datos necesarios del canal de web.

    - Coincide la predicción con los datos que muestra la tabla de power BI. 

- Paso 2
    ```SQL
    SELECT
    f.canal,
    f.origen,
    f.pedido_id,
    COUNT(*) AS lineas,
    SUM(f.importe_bruto) AS importe_pedido,
    ROUND(
        (SUM(f.importe_bruto) * 100.0 / SUM(SUM(f.importe_bruto)) OVER ())::numeric,
        2
    ) AS pct_del_total
    FROM dbt_diego_dev.fct_ventas_p6 AS f
    WHERE
        f.canal = 'web'
    GROUP BY f.canal, f.origen, f.pedido_id
    ORDER BY importe_pedido DESC;
    ```
    | canal   | origen           | pedido_id   | lineas   | importe_pedido   | pct_del_total   |
    |:--------|:-----------------|:------------|:---------|:-----------------|:----------------|
    | web     | api_pedidos      | P103        | 2        | 260.00           | 68.97           |
    | web     | api_pedidos      | P101        | 2        | 82.00            | 21.75           |
    | web     | archivo_sucursal | P202        | 1        | 35.00            | 9.28            |

    ```SQL
    SELECT
    f.canal,
    COUNT(*) AS lineas,
    SUM(f.importe_bruto) AS importe_pedido,
    ROUND(
        (SUM(f.importe_bruto) * 100.0 / SUM(SUM(f.importe_bruto)) OVER ())::numeric,
        2
    ) AS pct_del_total
    FROM dbt_diego_dev.fct_ventas_p6 AS f
    GROUP BY f.canal
    ORDER BY importe_pedido DESC;
    ```
    | canal     | lineas   | importe_pedido   | pct_del_total   |
    |:----------|:---------|:-----------------|:----------------|
    | sin_canal | 1        | 1000.00          | 49.58           |
    | tienda    | 3        | 640.00           | 31.73           |
    | web       | 5        | 377.00           | 18.69           |

    - La suma de los porcentajes sí coincide con la tabla de Power BI, y la suma da 100%.

- Paso 3
    - Antes de seleccionar Papelería sé que la venta de todos los canales bajará, porque ahora contará sólo los productos que pertenecen a papelería.
    - Porcentajes:
        - Web: 82.22 %
        - Tienda: 17.78% 
    | canal   | lineas   | importe_pedido   | pct_del_total   |
    |:--------|:---------|:-----------------|:----------------|
    | web     | 3        | 185.00           | 82.22           |
    | tienda  | 1        | 40.00            | 17.78           |

    - Mis predicciones coincidieron con la tabla de Power BI. 
    | canal     | Ventas   | Ventas web   | Ventas todos los canales   | % del total   |
    |:----------|:---------|:-------------|:---------------------------|:--------------|
    | sin_canal | nan      | 185.00       | 225.00                     | nan           |
    | web       | 185.00   | 185.00       | 225.00                     | 82.22%        |
    | tienda    | 40.00    | 185.00       | 225.00                     | 17.78%        |
    Total       | 225.00   | 185.00       | 225.00                     | 100.00%       |