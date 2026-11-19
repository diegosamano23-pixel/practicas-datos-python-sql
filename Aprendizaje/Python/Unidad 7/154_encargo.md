# Ejercicio 154. Hipótesis nula y alternativa

Una hipótesis estadística plantea una afirmación sobre un valor poblacional, como una media. La hipótesis nula (H₀) es el punto de partida del contraste. La hipótesis alternativa (H₁) expresa qué tipo de diferencia se quiere detectar. Una alternativa bilateral admite cambios en ambas direcciones. Una alternativa unilateral fija una dirección antes de analizar los resultados. [NIST, contraste para la media de una población](https://www.itl.nist.gov/div898/handbook/prc/section2/prc22.htm).

Por ejemplo, una máquina llena bolsas cuyo peso promedio de referencia es de 500 g. Si se quiere detectar cualquier cambio, H₀ plantea que la media poblacional es 500 g y H₁ plantea que es distinta de 500 g. Si el objetivo se fija de antemano en detectar bolsas con un promedio por debajo de 500 g, H₁ plantea que la media es menor que 500 g y H₀ incluye 500 g y los valores superiores.

1. Crea `154_hipotesis.py`. En comentarios al principio, define qué representa μ y escribe H₀ y H₁ para dos preguntas sobre un proceso de entregas con referencia de 40 minutos. La primera pregunta busca detectar cualquier cambio respecto a 40. La segunda pregunta busca determinar si un nuevo proceso redujo el promedio por debajo de 40. Fija ambas hipótesis según cada objetivo antes de calcular la media.
2. Para practicar con el segundo caso, guarda la muestra de tiempos en minutos `[34, 42, 37, 39, 41, 36, 44, 35]`. Calcula con NumPy la media muestral y la diferencia con signo, `media_muestral - referencia`. Muestra ambas en minutos.
3. Explica qué indica el signo en esta muestra y si por sí solo permite concluir que la media poblacional bajó.

Ejecuta `py 154_hipotesis.py` desde Unidad 7. La práctica termina al formular las hipótesis y describir la muestra. En el siguiente ejercicio se cuantificará la evidencia.

- ¿Qué diferencia hay entre μ y la media que imprime tu código?
- Si el objetivo se fijó en detectar una reducción y la media muestral sale por encima de 40, ¿cambiarías la alternativa para buscar un aumento con esos mismos resultados? ¿Por qué?
