- Paso 1
    - Tamaño de archivo antes de quitar fecha y hora automáticas: 25.1 MB
    - Tamaño de archivo después de: 66.6 KB
    - La columna que causaba este problema era la de valido_hasta, porque cuando tomaba una fecha hasta 9999, power BI creaba un calendario día por día hasta 9999. Causando
    que el archivo subiera mucho su tamaño.

- Paso 2
    - Se tomó como tabla de fechas la columna 'fecha' de dim_fecha_p6. Power BI no mostró ningún error.
    - La tabla tiene una fila por día (30 filas) para el mes de noviembre de 2026.
    - El calendario no tiene huevos, empieza desde el día 1 y termina en el día 30.
    - Fecha mínima: 11/11/2026 o 2026-11-11 cae dentro del calendario
    - Fecha máxima: 12/11/2026 o 2026-11-12 cae dentro del calendario

- Paso 3
    - De la tabla de tipo_dia de Power BI
        - Noviembre de 2026 tiene 21 días entre semana
        - Noviembre de 2026 tiene 9 días de fin de semana.

    - El total de noviembre fue de $2017, el cual fue todo entre semana, porque los únicos 2 días registrados caen entre semana.
    - 11 y 12 de noviembre fueron entre semana.