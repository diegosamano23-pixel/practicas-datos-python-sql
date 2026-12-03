- Paso 1
    - Ventas:
        - Primera fecha: 2026-10-01
        - Última fecha: 2026-11-20
    - Calendario:
        - Primera fecha: 2026-10-01
        - Última fecha: 2026-11-30
    - Periodo incompleto: 2026-11-21 -> 2026-11-30

- Paso 2
    | nombre_mes   | Ventas   | Ventas mes anterior   |
    |:-------------|:---------|:----------------------|
    | octubre      | 8040     | nan                   |
    | noviembre    | 5250     | 8040                  |
    | Total        | 13290    | 8040                  |

    - Utilizando Variación %
    | nombre_mes   | Ventas   | Ventas mes anterior   | Variacion %   |
    |:-------------|:---------|:----------------------|:--------------|
    | octubre      | 8040     | nan                   | nan           |
    | noviembre    | 5250     | 8040                  | -34.70%       |
    | Total        | 13290    | 8040                  | 65.30%        |

    - La tabla muestra que noviembre cayó en un 34.70% en ventas respecto a Octubre.

- Paso 3
    - Predicción antes de usar segmentación por días:
        - El mes de noviembre mostrará una cantidad menor en Ventas mes anterior, porque ya no se estarían mostrando TODAS las ventas del mes anterior,
        ahora solamente se mostrarán del 1 al 20 de octubre. 
        
        | nombre_mes   | Ventas   | Ventas mes anterior   | Variacion %   |
        |:-------------|:---------|:----------------------|:--------------|
        | octubre      | 5360     | nan                   | nan           |
        | noviembre    | 5250     | 5360                  | -2.05%        |
        | Total        | 10610    | 5360                  | 97.95%        |

    - Por canal:
        | nombre_mes   | canal   | Ventas   | Ventas mes anterior   | Variacion %   |
        |:-------------|:--------|:---------|:----------------------|:--------------|
        | octubre      | tienda  | 3125     | nan                   | nan           |
        | octubre      | web     | 2235     | nan                   | nan           |
        | noviembre    | tienda  | 3135     | 3125                  | 0.32%         |
        | noviembre    | web     | 2115     | 2235                  | -5.37%        |
        | Total        | nan     | 10610    | 5360                  | 97.95%        |
    
    - Por el momento, vamos bien con las ventas por tienda respecto al mes anterior, de hecho, vamos un 0.32% arriba en ese canal. Por otro lado,
    las ventas de la web están bajas un 5.37% respecto al mes anterior, considerando un periodo igual, del día 1 al 20 de octubre.