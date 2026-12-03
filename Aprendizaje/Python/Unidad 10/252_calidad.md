- Paso 1
    | Cifra                                          | Valor en el tablero   | Filtros (mes, días, canal)                                           |
    |:-----------------------------------------------|:----------------------|:---------------------------------------------------------------------|
    | Ventas                                         | $5,250.00             | (noviembre, 1 al 20, todos)                                          |
    | Ventas mes anterior                            | $5,360.00             | (octubre, 1 al 20 (noviembre desplazado por DATEADD), todos)         |
    | Variación                                      | -$110.00              | (noviembre, 1 al 20, todos)                                          |
    | Variación %                                    | -2.05%                | (noviembre, 1 al 20, todos)                                          |
    | Ventas | tienda                                | $3,135.00             | (noviembre, 1 al 20, tienda)                                         |
    | Ventas | web                                   | $2,115.00             | (noviembre, 1 al 20, web)                                            |
    | Ventas mes anterior | tienda                   | $3,125.00             | (octubre, 1 al 20, tienda)                                           |
    | Ventas mes anterior | web                      | $2,235.00             | (octubre, 1 al 20, web)                                              |
    | Día 8 en gráfico de líneas Ventas              | $185.00               | (noviembre, día 8, todos)                                            |
    | Día 8 en gráfico de líneas Ventas mes anterior | $295.00               | (octubre, día 8, todos)                                              |

- Paso 2
    | Valor de control   | Diferencia   | Estado   |
    |:-------------------|:-------------|:---------|
    | $5,250.00          | 0            | Coincide |
    | $5,360.00          | 0            | Coincide |
    | -$110.00           | 0            | Coincide |
    | -2.05%             | 0            | Coincide |
    | $3,135.00          | 0            | Coincide |
    | $2,115.00          | 0            | Coincide |
    | $3,125.00          | 0            | Coincide |
    | $2,235.00          | 0            | Coincide |
    | $185.00            | 0            | Coincide |
    | $295.00            | 0            | Coincide |

- Paso 3
    | Valor de control   | Diferencia   | Estado      |
    |:-------------------|:-------------|:------------|
    | $8,040.00          | 2680         | No coincide |

    - No coincide porque octubre tiene más ventas después del día 20. No es igual sumar las ventas en un periodo que tomando todo el mes.
    - La consulta no es equivalente, hace falta el filtro de rango de fecha para que sí lo sea. 