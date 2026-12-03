# Comprobación de datos de ejercicio 237

- Paso 2.
    - Cantidades de filas en cada tabla:
        - fct_ventas_p6 : 9
        - dim_producto_p6 : 5
        - dim_fecha_p6 : 30
        - dim_canal_p6 : 3

    - Cantidades de filas con consulta en PostgreSQL:
    | tabla           | filas   |
    |:----------------|:--------|
    | dim_canal_p6    | 3       |
    | dim_fecha_p6    | 30      |
    | dim_producto_p6 | 5       |
    | fct_ventas_p6   | 9       |

    - Comparación de filas:
    | tabla           | filas en Power BI   | filas en SQL   | ¿Coinciden?   |
    |:----------------|:--------------------|:---------------|:--------------|
    | dim_canal_p6    | 3                   | 3              | Sí            |
    | dim_fecha_p6    | 30                  | 30             | Sí            |
    | dim_producto_p6 | 5                   | 5              | Sí            |
    | fct_ventas_p6   | 9                   | 9              | Si            |

- Paso 3.
    - Origen:
        - Servidor: localhost
        - Base: northwind
        - Esquema: dbt_diego_dev
        - Tablas:
            - dim_canal_p6
            - dim_fecha_p6
            - dim_producto_p6
            - fct_ventas_p6
    - Modo:
        - Importar: significa que las tablas que estamos seleccionando se copiarán a Power BI, y podremos trabajar con las tablas y sus datos que ya tenían en postgreSQL.
    - Pasos aplicados:
        1. Origen. 
        2. Navegación. 
    - ¿Cómo se actualiza? Al correr un dbt build con un lote nuevo, lo único que hay que hacer en power BI es ir a 'Inicio' y seleccionar 'Actualizar'. 
    - Credenciales: Power BI guarda las credenciales en su configuarción, en el perfil de Windows, pero lo hace de manera cifrada. Estas no van dentro del archivo .pbix.