# Ejercicio 148. Ley de los grandes números

La media acumulada usa todas las observaciones desde el inicio hasta el tamaño elegido. Para ensayos independientes con la misma distribución y esperanza finita, esta media converge a la esperanza al crecer el número de ensayos. Una trayectoria puede alejarse temporalmente. [OpenStax, promedio a largo plazo](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation).

Si una moneda justa da `[1, 0, 1, 1]`, con 1 para cara, el promedio de los primeros dos lanzamientos es 0.5 y el de los primeros cuatro es 0.75. En ese paso se aleja de la esperanza 0.5.

1. Crea `148_ley_grandes_numeros.py`. Con semilla 123, genera una sola secuencia de 10 000 tiradas independientes de un dado justo con `rng.integers(1, 7, size=10000)`. Su esperanza es 3.5.
2. Recorre los tamaños `[5, 10, 100, 1000, 10000]`. Para cada n, calcula con NumPy la media de `tiradas[:n]` y su distancia absoluta a 3.5 mediante `abs(media - 3.5)`.
3. Muestra el tamaño, la media acumulada y la distancia a la esperanza. Presenta los decimales con cuatro cifras. Usa las medias completas para calcular la distancia.

Responde qué representa `tiradas[:100]`, qué ocurre con la distancia al pasar de 5 a 10 tiradas y qué indica la comparación de las 10 000 tiradas con la esperanza.

Ejecuta `py 148_ley_grandes_numeros.py` desde Unidad 7. La explicación puede quedar en el chat o en comentarios.
