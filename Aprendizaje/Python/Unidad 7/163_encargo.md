# Ejercicio 163. Potencia y efecto mínimo detectable

La potencia es la probabilidad de rechazar la hipótesis nula cuando existe un efecto real de una magnitud especificada. Una potencia de 80 % para una reducción de 3 minutos significa que, si la reducción poblacional fuera de 3 minutos, alrededor del 80 % de las repeticiones del mismo estudio detectarían la reducción con el criterio fijado.

El efecto mínimo detectable (EMD) es la menor magnitud de efecto para alcanzar una potencia objetivo bajo un diseño. Depende del tamaño muestral, la variabilidad, el nivel de significancia y la prueba. El mínimo práctico, en cambio, depende del objetivo operativo del negocio. [NIST, tamaño de muestra y potencia](https://itl.nist.gov/div898/handbook/prc/section2/prc222.htm).

## Entorno y ejemplo

Usamos `sqrt` de `math` y `NormalDist` de `statistics`. Ambos módulos vienen con Python. Retomamos la prueba z unilateral del 155 para planear un estudio de una media con desviación poblacional conocida. Para buscar una reducción con nivel alfa, el EMD se calcula multiplicando el error estándar por la suma de los cuantiles normales de 1 − alfa y de la potencia objetivo.

Por ejemplo, para tiempos de inspección con desviación poblacional de 6 minutos y una muestra de 36 inspecciones, el error estándar es 1 minuto.

```python
from math import sqrt
from statistics import NormalDist

normal = NormalDist()
z_alfa = normal.inv_cdf(0.95)
z_potencia = normal.inv_cdf(0.80)

error_estandar = 6 / sqrt(36)
emd = (z_alfa + z_potencia) * error_estandar
print(f"{emd:.2f} minutos")
```

`inv_cdf(p)` recibe una probabilidad acumulada entre 0 y 1 y devuelve el valor z que deja esa proporción a su izquierda. Es la operación inversa de `cdf(z)`, que usaste en el 155. Aquí obtenemos cuantiles de aproximadamente 1.6449 y 0.8416. El ejemplo imprime 2.49 minutos. [Python, NormalDist.inv_cdf](https://docs.python.org/3.14/library/statistics.html#statistics.NormalDist.inv_cdf).

## Tu práctica

1. Crea `163_potencia_efecto_minimo.py`. Supón una población normal de tiempos de entrega, una muestra aleatoria de entregas independientes y una desviación poblacional conocida en cada escenario. Antes de medir, queremos planear una prueba z unilateral para detectar una reducción frente a la referencia de 40 minutos. Fija alfa en 0.05 y la potencia objetivo en 0.80.
2. Usa una lista de diccionarios con tres escenarios: A tiene n = 16 y desviación 8 minutos, B tiene n = 64 y desviación 8 minutos, C tiene n = 64 y desviación 16 minutos. Usa una función para calcular el error estándar y el EMD de cada escenario. Muestra ambos resultados en minutos con dos decimales.
3. La operación considera relevante ahorrar 3 minutos en promedio. Compara ese valor con el EMD sin redondear. Indica qué escenarios alcanzarían al menos la potencia objetivo para una reducción real de 3 minutos, según los supuestos del ejercicio.

Ejecuta `py 163_potencia_efecto_minimo.py` desde Unidad 7. Si tienes activado un entorno virtual, puedes usar `python`.

- Si una reducción real de 3 minutos se detecta con potencia del 80 %, ¿qué significa al repetir el mismo estudio?
- ¿Qué efecto tienen el tamaño muestral y la desviación al comparar A con B y B con C?
