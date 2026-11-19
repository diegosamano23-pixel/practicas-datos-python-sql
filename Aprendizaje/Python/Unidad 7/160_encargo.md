# Ejercicio 160. Tamaño del efecto

El tamaño del efecto expresa la magnitud de una diferencia. Para tiempos de trabajo, la diferencia de medias en minutos ya es una medida de efecto interpretable. El p-valor, la magnitud del efecto y la incertidumbre del intervalo responden preguntas distintas. La importancia práctica depende de cuánto cambio necesita el negocio. [ASA, significancia estadística y p-valores](https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf).

## Preparar el entorno

Reutilizamos `ttest_ind` de SciPy y usamos `mean` del módulo estándar `statistics`. Comprueba que el Python con el que vas a ejecutar tiene SciPy.

```powershell
py -c "from scipy.stats import ttest_ind; print('SciPy listo')"
```

Si falta SciPy, usa `py -m pip install scipy`. Si estás en un entorno virtual activado, usa `python` en la comprobación, la instalación y la ejecución.

## Ejemplo con tiempos para revisar facturas

```python
from statistics import mean
from scipy.stats import ttest_ind

manual = [12, 13, 11, 12]
asistido = [9, 10, 11, 10]
diferencia = mean(asistido) - mean(manual)

resultado = ttest_ind(asistido, manual, equal_var=False, alternative="two-sided")
intervalo = resultado.confidence_interval(confidence_level=0.95)
print(f"Diferencia: {diferencia:.2f} minutos")
print(f"IC del 95 %: [{intervalo.low:.2f}, {intervalo.high:.2f}] minutos")
print(f"p-valor: {resultado.pvalue:.4f}")
```

`mean` recibe los tiempos de un grupo y devuelve su promedio. `confidence_interval` es un método del resultado de Welch y devuelve los dos límites de la diferencia poblacional, con el mismo orden de grupos que usaste en la prueba. Accedes a los límites con `.low` y `.high`. [SciPy, ttest_ind](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html).

En el ejemplo la diferencia observada es de −2 minutos y el intervalo va de −3.41 a −0.59. Si el negocio requiere un ahorro de 3 minutos, el umbral en la escala asistido menos manual es −3. El intervalo abarca valores con ahorros de al menos 3 minutos y valores con ahorros menores.

## Tu práctica

1. Crea `160_tamano_efecto.py`. Retoma los tiempos del 156 para comparar los métodos de empaque. Actual: `[19, 22, 23, 25, 24, 20, 21, 26]`. Nuevo: `[16, 19, 20, 21, 17, 23, 18]`. Mantén el orden nuevo menos actual, las muestras independientes y la prueba bilateral de Welch.
2. Reporta el tamaño del efecto en minutos como diferencia de medias, el intervalo del 95 % de esa diferencia y el p-valor. Usa dos decimales para tiempos y cuatro para p. Interpreta usando los valores completos.
3. Supón que el negocio requiere **ahorrar al menos 4 minutos en promedio** para adoptar el cambio. Escribe si la diferencia observada cumple ese objetivo. Examina el intervalo frente al umbral de −4 minutos y explica qué grado de certeza tienes sobre alcanzar el objetivo, por separado de la evidencia de una diferencia poblacional.

Ejecuta `py 160_tamano_efecto.py` desde Unidad 7.

- ¿Qué te dice el intervalo sobre el ahorro requerido de 4 minutos?
- ¿Por qué un p-valor menor que 0.05 para igualdad de medias no resuelve por sí solo la decisión de adopción?
