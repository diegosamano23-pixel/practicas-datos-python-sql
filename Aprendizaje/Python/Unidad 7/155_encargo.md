# Ejercicio 155. Estadístico, p-valor y supuestos

En una prueba z para la media, el estadístico z expresa la distancia entre la media muestral y la referencia en unidades de error estándar. El p-valor mide qué tan frecuente sería obtener un resultado tan extremo como el observado, o más, en la dirección de la alternativa y bajo el modelo nulo. [NIST, valores críticos y p-valores](https://www.itl.nist.gov/div898/handbook/prc/section1/prc131.htm).

Por ejemplo, una máquina llena bolsas con un peso promedio de referencia de 500 g. Para detectar una disminución, si la media muestral es 496 g y el error estándar es 2 g, z vale −2. Bajo la referencia de 500 g y los supuestos de la prueba, alrededor del 2.28 % de las muestras producirían un promedio de 496 g o menos.

1. Crea `155_p_valor.py`. Reutiliza la muestra del 154 `[34, 42, 37, 39, 41, 36, 44, 35]` y su hipótesis de reducción respecto a 40 minutos. Supón que las entregas se seleccionaron al azar, son independientes y sus tiempos provienen de una población normal con desviación poblacional conocida de 4 minutos. Fija el nivel de significancia en 0.05.
2. Calcula la media muestral, la diferencia respecto a la referencia y el error estándar. Divide la diferencia entre el error estándar para obtener z. Para la hipótesis nula de 40 minutos o más, usa 40 como el valor de frontera al calcular la distribución de referencia.
3. Importa `NormalDist` desde `statistics`. Usa `NormalDist().cdf(z)` para obtener la probabilidad acumulada a la izquierda, que en esta prueba unilateral es el p-valor. Muestra z y el p-valor con cuatro decimales. Compara el p-valor completo con 0.05 y muestra si rechazas H₀ o si la evidencia es insuficiente para rechazarla. [Python, NormalDist.cdf](https://docs.python.org/3.14/library/statistics.html#statistics.NormalDist.cdf).

Ejecuta `py 155_p_valor.py` desde Unidad 7.

- ¿Qué resultado posible de otra muestra está contando el p-valor y qué promedio poblacional se supone para calcularlo?
- Si el p-valor supera 0.05, ¿qué puedes concluir sobre la evidencia de una reducción?
- Si ocho filas fueran mediciones de una sola entrega, ¿qué supuesto de la prueba quedaría en duda?
