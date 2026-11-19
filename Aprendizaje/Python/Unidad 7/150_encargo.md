# Ejercicio 150. Error estándar

El error estándar de la media describe cuánto varían los promedios entre muestras del mismo tamaño. Con observaciones independientes de una misma población, se calcula como `sigma / sqrt(n)`. La desviación poblacional sigma describe la variación entre observaciones individuales. Por ejemplo, si sigma es 12 minutos, el error estándar es 4 minutos con n igual a 9 y 2 minutos con n igual a 36. [OpenStax, error estándar de la media](https://openstax.org/books/introductory-statistics-2e/pages/7-1-the-central-limit-theorem-for-sample-means-averages).

1. Crea `150_error_estandar.py`. Usa semilla 123 y un modelo de tiempos en minutos con media 40 y desviación estándar 8. Recorre `[4, 16, 64]` y genera una matriz de 4000 muestras independientes por tamaño con `rng.normal(loc=40, scale=8, size=(4000, n))`.
2. Calcula una media por fila. Para cada tamaño imprime la desviación de los tiempos individuales con `np.std(muestras, ddof=0)`, la desviación de las 4000 medias con `np.std(medias, ddof=0)` y el error estándar teórico con `8 / np.sqrt(n)`.
3. Toma la primera fila de cada matriz. Calcula su desviación muestral con `np.std(muestras[0], ddof=1)` y estima el error estándar dividiendo esa desviación entre `np.sqrt(n)`. Presenta las medidas con cuatro decimales y en minutos.

Ejecuta `py 150_error_estandar.py` desde Unidad 7. Explica cuál medida describe tiempos individuales y cuál describe promedios. Compara qué ocurre con el error estándar al pasar de 4 a 16 observaciones por muestra.
