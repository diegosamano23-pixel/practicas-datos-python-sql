- Paso 1
    - Ventas altas (lento): 197,393,977
    - Ventas altas: 197,393,977

- Paso 2
    | Medida               | Medición 1   | Medición 2   | Medición 3   | Mediana (ms)   |
    |:---------------------|:-------------|:-------------|:-------------|:---------------|
    | Ventas altas (lento) | 235          | 248          | 240          | 240            |
    | Ventas altas         | 48           | 66           | 56           | 56             |

    - Utilizando la mediana podemos decir que ventas altas es 240/56 = 4.29 veces más rápida que ventas altas (lento)

- Paso 3
    - Del script de 253_control.py se obtiene lo siguiente:
        Filas cargadas:  500000
        Total de importe: $ 197393977
        Filas que cumplen: 263054
    - Coincide conn lo mostrado en las tarjetas

    - Lo costoso de la medida lenta no es SUMX por sí solo, sino ejecutar CALCULATE dentro de SUMX en cada una de las 500,000 filas, mientras que usar CALCULATE con un filtro directo sobre la columna redujo el tiempo de 240 ms a 56 ms (4.29 veces más rápido). El resultado del cambio es confiable porque ambas medidas producen el mismo valor y coinciden con un control independiente.