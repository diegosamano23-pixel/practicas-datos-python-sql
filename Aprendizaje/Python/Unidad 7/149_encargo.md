# Ejercicio 149. Teorema central del límite

Cada tirada de un dado justo se reparte por igual entre las seis caras. Si agrupas varias tiradas y calculas una media por grupo, obtienes una nueva distribución. Su centro teórico sigue en 3.5. Al crecer el tamaño del grupo, las medias se concentran y su forma se aproxima a una campana. [OpenStax, distribución muestral de las medias](https://openstax.org/books/introductory-statistics-2e/pages/7-1-the-central-limit-theorem-for-sample-means-averages).

Con tres filas `[[1, 3], [2, 6], [4, 4]]`, `np.mean(grupos, axis=1)` devuelve las medias `[2.0, 4.0, 4.0]`. En el ejercicio cada fila representa una muestra y cada elemento de una fila es una tirada.

1. Crea `149_teorema_central_limite.py`. Usa un generador con semilla 123. Recorre los tamaños de muestra `[1, 5, 30]`. Para cada tamaño n, genera 4000 filas con `rng.integers(1, 7, size=(4000, n))`.
2. Calcula la media de cada fila con `np.mean(grupos, axis=1)`. Muestra las formas de la matriz y del array de medias, el promedio de esas medias y su desviación estándar con cuatro decimales.
3. Para comparar la distribución, obtén `conteos, bordes = np.histogram(medias, bins=11, range=(0.75, 6.25))` en cada tamaño. Muestra los bordes y conteos. Cada conteo corresponde al intervalo entre dos bordes consecutivos. Divide entre 4000 si quieres expresarlo como frecuencia relativa. [NumPy, histograma](https://numpy.org/doc/stable/reference/generated/numpy.histogram.html).

Ejecuta `py 149_teorema_central_limite.py` desde Unidad 7. Explica qué representa cada uno de los 4000 elementos de `medias` cuando n es 30, cómo cambia la distribución de las medias entre n igual a 1 y 30, y qué cambia en la dispersión.
