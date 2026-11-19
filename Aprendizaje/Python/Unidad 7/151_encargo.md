# Ejercicio 151. Bootstrap

Partimos de una muestra de tiempos de entregas independientes. Bootstrap toma varias remuestras del mismo tamaño a partir de ella. En cada extracción se devuelve el valor al conjunto disponible, por lo que puede salir varias veces. Por ejemplo, de `[20, 25, 30]` se puede obtener `[25, 25, 20]`. [Stanford, bootstrap](https://web.stanford.edu/class/stats202/notes/Resampling/Bootstrap.html).

1. Crea `151_bootstrap.py`. Usa semilla 123 y la muestra `[31, 35, 36, 39, 42, 44, 48, 53]`, expresada en minutos. Muestra su media.
2. Genera 5000 remuestras de tamaño 8 con `rng.choice(tiempos, size=(5000, len(tiempos)), replace=True)`. Muestra la forma de la matriz y la primera fila. [NumPy, Generator.choice](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.choice.html).
3. Calcula una media por fila y muestra las primeras tres. Estima el error estándar bootstrap con `np.std(medias, ddof=1)`. Calcula también `np.std(tiempos, ddof=1) / np.sqrt(len(tiempos))` para comparar con la estimación del ejercicio anterior. Presenta las medidas en minutos y con cuatro decimales.

Ejecuta `py 151_bootstrap.py` desde Unidad 7. Explica por qué se usa reemplazo, qué representa cada elemento de la matriz y qué se remuestrearía si cada entrega aportara varias mediciones relacionadas.
