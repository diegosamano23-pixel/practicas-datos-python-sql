# Ejercicio 166. Estudio aplicado

Un estudio aplicado conecta una pregunta operativa con un diseño, una estimación y una recomendación. Define la decisión y el mínimo práctico antes de calcular. En el informe distingue lo observado en la muestra, lo que permite inferir el intervalo y qué acción respaldan los resultados. [ASA, significancia estadística y p-valores](https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf).

Por ejemplo, un taller compara dos procedimientos de inspección y necesita ahorrar al menos 3 minutos por pieza. Si estima un ahorro promedio de 4 minutos y su intervalo va de 1 a 7, el ahorro estimado supera el mínimo, pero el intervalo incluye ahorros menores. Con ese criterio, puede continuar la evaluación antes de decidir si cambia el procedimiento.

## Entorno y sintaxis

Usa `mean` y `stdev` de `statistics`, que viene con Python, y la prueba de Welch de SciPy, que ya usaste en el 156 y el 160. Comprueba la instalación en el intérprete con el que ejecutarás el análisis.

```powershell
py -c "from scipy.stats import ttest_ind; print('SciPy listo')"
```

Si falta el paquete, usa `py -m pip install scipy`. Con un entorno virtual activado, usa `python` para comprobar, instalar y ejecutar.

```python
from statistics import mean, stdev

tiempos_inspeccion = [8, 10, 12]
print(len(tiempos_inspeccion), mean(tiempos_inspeccion), stdev(tiempos_inspeccion))
```

`stdev` recibe al menos dos mediciones y devuelve la desviación estándar muestral en las mismas unidades. Aquí imprime tamaño 3, media 10 y desviación 2. Reutiliza `ttest_ind(nuevo, actual, equal_var=False, alternative="two-sided")` y `resultado.confidence_interval(confidence_level=0.95)` para analizar la diferencia. [SciPy, ttest_ind](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html).

## Tu práctica

Una papelería prueba una forma nueva de preparar pedidos. Se asignaron al azar 20 pedidos comparables a dos grupos de 10. Cada pedido se cronometró una vez, desde que inició la preparación hasta que quedó listo. Para el ejercicio, suponemos observaciones independientes y tiempos aproximadamente normales en cada grupo. Los datos son ficticios y están en minutos.

- Método actual: `[31, 28, 35, 30, 32, 27, 34, 29, 33, 31]`.
- Método nuevo: `[27, 25, 28, 24, 30, 26, 23, 29, 27, 25]`.

La papelería necesita ahorrar **al menos 4 minutos en promedio** para justificar cambiar el proceso.

1. Crea `166_estudio_aplicado.py`. Resume cada grupo con tamaño, media y desviación estándar muestral. Calcula la diferencia nuevo menos actual, su intervalo de confianza del 95 % y el p-valor bilateral de Welch. Muestra tiempos en minutos y redondea solo al imprimir. Ejecuta `py 166_estudio_aplicado.py` desde Unidad 7.
2. Crea `166_informe.md`. Incluye la pregunta operativa, la unidad de análisis, cómo se asignaron los grupos y por qué corresponde Welch para estas muestras. Indica las hipótesis para la comparación bilateral y usa un nivel de significancia de 0.05.
3. En el informe presenta la diferencia, el intervalo y el p-valor. Separa si hay evidencia de una diferencia de si los datos respaldan alcanzar el mínimo operativo. Cierra con una recomendación justificada y una limitación concreta del estudio.

- ¿Qué parte del intervalo importa para decidir si se alcanza el ahorro mínimo?
- ¿Qué información aporta la asignación aleatoria al interpretar la diferencia?
