- Paso 1
    - Ventas: 1950
    - Filas: 8
    - Datos hasta: 2026-12-04

    - Después de actualizar:
        - Ventas: 2455
        - Filas: 10
        - Datos hasta: 2026-12-05

- Paso 2
    - Después del rename a ventas_x.csv mostró el error:
        - File or Folder: No se pudo encontrar el archivo '<carpeta_del_proyecto>\Aprendizaje\Python\Unidad 10\254_datos\ventas.csv'.
        - Las tarjetas siguen mostrando los datos anteriores:
            - Ventas: 2455
            - Filas: 10
            - Datos hasta: 2026-12-05
    - Después del rename a ventas.csv no mostró ningún error:
        - Ventas: 2455
        - Filas: 10
        - Datos hasta: 2026-12-05

- Paso 3
    - Después de cambiar la columna importe a monto:
        - 1 consulta está bloqueada por el siguiente error:
            ventas
            No se encontró la columna 'importe' de la tabla.
        - En Transformar Datos:
            - Falló en el paso: Tipo cambiado
        - Valores mostrados en los dos fallos:
            - Ventas: 2455
            - Filas: 10
            - Datos hasta: 2026-12-05
    - Restaurando a la v1 de ventas no hubo errores al actualizar:
        - Ventas: 1950
        - Filas: 8
        - Datos hasta: 2026-12-04

- Registro:
    | Fecha y hora   | Cambio en la fuente   | Resultado   | Filas         | Ventas          | Datos hasta           | Mensaje de error                | Acción                   |
    |:---------------|:----------------------|:------------|:--------------|:----------------|:----------------------|:--------------------------------|:-------------------------|
    | 02/12 ~10:50   | Carga inicial         | Correcta    | 8             | 1950            | 04/12/2026            | -                               | -                        |
    | 02/12 ~10:55   | Segunda carga         | Correcta    | 10            | 2455            | 05/12/2026            | -                               | -                        |
    | 02/12 ~11:00   | Archivo renombrado    | Falló       | 10 (anterior) | 2455 (anterior) | 05/12/2026 (anterior) | No se pudo encontrar el archivo | Restaurar nombre         |
    | 02/12 ~11:03   | Nombre restaurado     | Correcta    | 10            | 2455            | 05/12/2026            | -                               | -                        |
    | 02/12 ~11:05   | Columna renombrada    | Falló       | 10 (anterior) | 2455 (anterior) | 05/12/2026 (anterior) | No se pudo encontrar la columna | Restaurar version original |
    | 02/12 ~11:10   | v1 restaurada         | Correcta    | 8             | 1950            | 04/12/2026            | -                               | -                        |

    - Ante un cambio de esquema en los datos de origen, primero pausaría o aislaría la carga automática y ejecutaría pruebas/controles para verificar tipos de datos, columnas faltantes o renombradas y cómo impactan las consultas SQL, transformaciones y medidas del tablero. Avisaría de inmediato a los responsables de ingeniería o datos que mantienen el origen/ETL y a los consumidores o líderes del negocio afectados por el informe (como la gerente o analistas que dependan de las cifras).