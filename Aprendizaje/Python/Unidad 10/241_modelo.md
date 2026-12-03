- Paso 1
    - Relaciones creadas por Power BI
        - dbt_diego_dev.fct_ventas_p6 *:1 dbt_diego_dev.dim_canal_p6
            - canal <-> canal
            - Cardinalidad: varios a uno.
            - Dirección: único
        - dbt_diego_dev.fct_ventas_p6 *:1 dbt_diego_dev.dim_producto_p6
            - producto_sk <-> producto_sk
            - Cardinalidad: varios a uno.
            - Dirección: único

- Paso 2
    - Cree la relación de:
        - dbt_diego_dev.fct_ventas_p6 *:1 dbt_diego_dev.dim_fecha_p6
        - Cardinalidad: varios a uno.
        - Dirección: único
    - Se creó porque el calendario de dim_fecha_p6 se relaciona con fct_ventas_p6. fct_ventas_p6 puede tomar varias fechas de dim_fecha_p6

- Paso 3
    - Tabla por categoría:
    | categoria   | Suma de importe_bruto   |
    |:------------|:------------------------|
    | Papelería   | 225.00                  |
    | Electrónica | 720.00                  |
    | Escritura   | 72.00                   |
    | Mochilas    | 1,000.00                |
    Total: 2017
    
    - Con consulta por categoría en SQL:
    | categoria   | suma_importe_bruto   |
    |:------------|:---------------------|
    | Papelería   | 225.00               |
    | Electrónica | 720.00               |
    | Escritura   | 72.00                |
    | Mochilas    | 1000.00              |
    Total: 2017

    - Tabla por canal:
    | canal     | Suma de importe_bruto   |
    |:----------|:------------------------|
    | sin_canal | 1,000.00                |
    | tienda    | 640.00                  |
    | web       | 377.00                  |
    Total: 2017

    - Con consulta por canal en SQL:
    | canal     | suma_importe_bruto   |
    |:----------|:---------------------|
    | web       | 377.00               |
    | sin_canal | 1000.00              |
    | tienda    | 640.00               |
    Total: 2017

    - Comprobación con README de proyecto 6:
    Ficha C, pedidos y ticket promedio por canal:

    | canal | ingreso | pedidos | ticket |
    | --- | --- | --- | --- |
    | sin_canal | 1000.00 | 1 | 1000.00 |
    | tienda | 640.00 | 3 | 213.33 |
    | web | 377.00 | 3 | 125.67 |