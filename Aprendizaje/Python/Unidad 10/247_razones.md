- Paso 2
    | canal     | Ventas   | Meta   | % cumplimiento (barra)   | % cumplimiento   |
    |:----------|:---------|:-------|:-------------------------|:-----------------|
    | web       | 377.00   | 300    | 125.67%                  | 125.67%          |
    | tienda    | 640.00   | 800    | 80.00%                   | 80.00%           |
    | sin_canal | 1,000.00 | 0      | Infinito                 | nan              |
    | Total     | 2,017.00 | 1100   | 183.36%                  | 183.36%          |

- Paso 3
    | canal     | Ventas   | Meta   | % cumplimiento (barra)   | % cumplimiento   | Ventas con meta   | % cumplimiento real   |
    |:----------|:---------|:-------|:-------------------------|:-----------------|:------------------|:----------------------|
    | sin_canal | 1,000.00 | 0      | Infinito                 | nan              | nan               | nan                   |
    | tienda    | 640.00   | 800    | 80.00%                   | 80.00%           | 640.00            | 80.00%                |
    | web       | 377.00   | 300    | 125.67%                  | 125.67%          | 377.00            | 125.67%               |
    | Total     | 2,017.00 | 1100   | 183.36%                  | 183.36%          | 1017.00           | 92.45%                |

    - El porcentaje de cumplimiento y el porcentaje de cumplimiento real son distintos porque:
        - Uno toma el total de ventas / total de meta (% de cumplimiento) y otro toma el total de ventas con meta / total de meta (% de cumplimiento real)
        En otras palabras, uno toma ventas que no tienen una meta y otro no, es por eso que dan distintos porcentajes. 
        