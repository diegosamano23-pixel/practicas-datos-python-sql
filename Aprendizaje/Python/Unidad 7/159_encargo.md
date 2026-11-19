# Ejercicio 159. Alternativa no paramétrica

La prueba U de Mann–Whitney compara dos grupos independientes mediante rangos. Un rango es la posición de un dato al ordenar juntos los valores de los dos grupos. El menor recibe rango 1. La prueba evalúa si las distribuciones poblacionales son iguales y no necesita asumir normalidad. Una diferencia entre distribuciones puede involucrar su ubicación, dispersión o forma, así que una conclusión sobre medianas requiere supuestos adicionales. [SciPy, mannwhitneyu](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html).

## Preparar el entorno

`mannwhitneyu` y `rankdata` pertenecen al mismo paquete externo SciPy del ejercicio 158. Comprueba el intérprete que vas a usar desde PowerShell en Unidad 7.

```powershell
py -c "from scipy.stats import mannwhitneyu, rankdata; print('SciPy listo')"
```

Si aparece que falta SciPy, usa `py -m pip install scipy`. Si trabajas con un entorno virtual activado, sustituye `py` por `python` tanto en la comprobación e instalación como al ejecutar. [Python, instalación de paquetes](https://docs.python.org/3/installing/index.html).

## Ejemplo con tiempos de revisión

```python
from scipy.stats import mannwhitneyu, rankdata

manual = [2, 7, 9]
asistido = [1, 4, 6]

rangos = rankdata(manual + asistido)
print(rangos[:len(manual)])
print(rangos[len(manual):])

resultado = mannwhitneyu(manual, asistido, alternative="two-sided", method="exact")
print(resultado.statistic, resultado.pvalue)
```

- `manual + asistido` concatena dos listas de Python. `rankdata` asigna rangos sobre la lista combinada y los devuelve en el orden de entrada. Por eso separamos los rangos de cada grupo usando como corte el tamaño del primero. El resultado es `[2, 5, 6]` para manual y `[1, 3, 4]` para asistido. [SciPy, rankdata](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.rankdata.html).
- `mannwhitneyu` recibe las dos listas originales por separado. `alternative="two-sided"` evalúa diferencias en cualquier dirección. `method="exact"` calcula el p-valor a partir de la distribución exacta de U bajo la nula en este caso de muestras pequeñas sin empates.
- `resultado.statistic` devuelve U para el primer grupo y `resultado.pvalue` devuelve el p-valor. En el ejemplo son 7 y 0.4. [SciPy, mannwhitneyu](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.mannwhitneyu.html).

## Tu práctica

1. Crea `159_mann_whitney.py`. Vas a comparar tiempos en minutos de pedidos distintos e independientes asignados al azar a dos estaciones de revisión. Usa A `[21, 24, 25, 30, 42, 95]` y B `[12, 15, 18, 20, 23, 29]`. Escribe H₀ y H₁ para una comparación bilateral de las distribuciones poblacionales. Fija el nivel de significancia en 0.05.
2. Muestra los rangos conjuntos de A y B por separado. Pasa primero A y después B a la prueba U con las mismas opciones del ejemplo. Imprime U y el p-valor y escribe tu conclusión sobre las distribuciones. Los datos se eligieron sin empates para practicar el método exacto.
3. Como comprobación de cómo se asignan los rangos, imagina que el último 95 de A cambia a 190. Razona qué ocurriría con su rango y con el p-valor mientras se mantenga el mismo orden de los datos. Puedes comprobarlo en Python.

Ejecuta `py 159_mann_whitney.py` desde Unidad 7.

- ¿Qué compara la hipótesis nula de Mann–Whitney y qué comparaba Welch en el 156?
- ¿Por qué cambiar 95 a 190 mantendría o modificaría el resultado de la prueba?
