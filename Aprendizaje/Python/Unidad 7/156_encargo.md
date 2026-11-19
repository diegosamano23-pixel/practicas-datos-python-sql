# Ejercicio 156. Comparación de medias

Una prueba t de Welch compara las medias de dos poblaciones a partir de muestras independientes. Estima la variabilidad a partir de cada grupo y permite que las varianzas poblacionales sean distintas. El estadístico t expresa la diferencia observada en unidades del error estándar de esa diferencia. [NIST, prueba t para dos muestras](https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm).

Por ejemplo, si dos máquinas embotellan grupos distintos de botellas y quieres saber si el volumen promedio difiere, puedes usar una prueba bilateral de Welch. Si mides las mismas botellas dos veces, las mediciones están emparejadas por botella y la prueba para grupos independientes deja de corresponder al diseño.

1. Crea `156_comparacion_medias.py`. Imagina que pedidos comparables se asignaron al azar a dos métodos de empaque. Cada tiempo corresponde a un pedido distinto medido una vez. Usa los tiempos en minutos del método actual `[19, 22, 23, 25, 24, 20, 21, 26]` y del método nuevo `[16, 19, 20, 21, 17, 23, 18]`.
2. Antes del cálculo, escribe en comentarios las hipótesis para detectar cualquier diferencia entre los promedios poblacionales. Fija el nivel de significancia en 0.05 y documenta los supuestos del ejemplo. Hay independencia dentro y entre grupos y, como las muestras son pequeñas, suponemos tiempos aproximadamente normales en cada población.
3. Calcula el tamaño y la media de cada grupo. Muestra la diferencia en minutos como media del método nuevo menos media del actual. Importa `ttest_ind` desde `scipy.stats`. Pasa primero la muestra del método nuevo y luego la del actual. Usa `equal_var=False` para Welch y `alternative="two-sided"` para la alternativa bilateral. [SciPy, ttest_ind](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html).
4. Imprime `resultado.statistic` y `resultado.pvalue`, donde `resultado` guarda lo que devolvió la prueba. Compara el p-valor sin redondear con 0.05. Resume la dirección y magnitud de la diferencia observada y qué evidencia hay de una diferencia poblacional.

Ejecuta `py 156_comparacion_medias.py` desde Unidad 7.

- ¿Qué te indica el signo de la diferencia con el orden que usaste?
- ¿Para qué sirve `equal_var=False`? Si cada pedido se midiera con ambos métodos, ¿qué supuesto de la prueba dejaría de cumplirse?
