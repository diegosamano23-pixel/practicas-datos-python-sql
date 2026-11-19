# Ejercicio 157. Comparación de proporciones

Una proporción se obtiene dividiendo la cantidad de resultados de interés entre el total del grupo. Si una tasa pasa de 20 % a 25 %, el cambio absoluto es de 5 puntos porcentuales. El aumento relativo es 25 %, porque esos 5 puntos se comparan con el 20 % inicial.

Imagina una prueba con dos versiones de una página. Cada visitante se asigna al azar a una sola versión y se registra una vez como comprador o no comprador. Supón observaciones independientes.

| Versión | Visitantes | Compradores |
| --- | ---: | ---: |
| A, actual | 400 | 72 |
| B, nueva | 450 | 99 |

1. Crea `157_comparacion_proporciones.py`. Calcula las tasas muestrales y preséntalas en porcentajes. Usa el total de visitantes de cada versión como denominador.
2. Calcula la diferencia B menos A y muéstrala en puntos porcentuales. Calcula también el cambio porcentual relativo a A, usando la diferencia dividida por la proporción de A.
3. Comprueba que cada grupo tiene por lo menos 10 compradores y 10 no compradores. Calcula un intervalo de confianza aproximado del 95 % para la diferencia B menos A. Con proporciones entre 0 y 1, el error estándar estimado es la raíz cuadrada de la suma de los términos p × (1 − p) / n de cada grupo. Al igual que en el 152, suma y resta 1.96 veces ese error estándar al centro. Aquí el centro es la diferencia entre las proporciones muestrales. Muestra los límites en puntos porcentuales y conserva la precisión para comprobar si contienen cero. [Penn State, intervalo para dos proporciones](https://online.stat.psu.edu/stat200/Lesson09).
4. Escribe una conclusión que distinga la diferencia de las muestras de lo que permite concluir el intervalo sobre la diferencia poblacional.

Ejecuta `py 157_comparacion_proporciones.py` desde Unidad 7.

- ¿Por qué el denominador del cambio relativo es la tasa de A y qué representa la diferencia en puntos porcentuales?
- ¿Qué significa que el intervalo para B menos A incluya el cero?
