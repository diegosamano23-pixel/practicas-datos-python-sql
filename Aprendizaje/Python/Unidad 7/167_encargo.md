# Ejercicio 167. Evaluación de estadística

Esta evaluación cierra la Unidad 7. Vas a defender tu estudio del 166, revisar una interpretación equivocada y resolver una variante con datos emparejados.

## Sintaxis para un diseño emparejado

Dos mediciones están emparejadas cuando corresponden a la misma unidad. Por ejemplo, cuatro técnicos hacen la misma tarea con dos herramientas. La primera posición de ambas listas corresponde al mismo técnico, y así sucesivamente. La prueba t pareada estudia la media de las diferencias dentro de cada par. Supone que los pares son independientes y, para muestras pequeñas, que la distribución de las diferencias es aproximadamente normal. [SciPy, ttest_rel](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_rel.html).

```python
from scipy.stats import ttest_rel

manual = [20, 23, 24, 22]
asistida = [18, 19, 22, 21]
prueba = ttest_rel(asistida, manual, alternative="two-sided")
intervalo = prueba.confidence_interval(confidence_level=0.95)
print(prueba.pvalue, intervalo.low, intervalo.high)
```

Las listas tienen la misma longitud. Cada posición forma un par y el orden de los argumentos fija el sentido de la resta. El ejemplo devuelve un p-valor aproximado de 0.0374 y un intervalo de −4.25 a −0.25 unidades de tiempo para asistida menos manual.

`ttest_rel` viene del paquete SciPy. Comprueba el import con `py -c "from scipy.stats import ttest_rel; print('SciPy listo')"`. Si falta, instala con `py -m pip install scipy`. En un entorno virtual activado usa `python` en los tres pasos.

## Entrega

1. En `167_evaluacion.md`, defiende el estudio 166 en un párrafo breve. Explica qué midió, por qué se compararon grupos independientes y cómo se justificó la recomendación.
2. Corrige esta afirmación en el mismo documento. «Como el p-valor fue 0.0005, ya se confirmó un ahorro de al menos cuatro minutos para cada pedido». Identifica por separado qué dice el p-valor, qué dice el intervalo y a qué promedio se refieren.
3. Crea `167_evaluacion.py` para una prueba nueva. La papelería usa ocho pedidos de práctica distintos. Prepara cada pedido con ambos métodos, en orden aleatorio por pedido. Cada posición de las dos listas corresponde al mismo pedido. Supón pares independientes y diferencias aproximadamente normales.
   - Método actual: `[29, 31, 28, 36, 34, 27, 33, 30]` minutos.
   - Método nuevo: `[23, 26, 25, 30, 28, 23, 27, 25]` minutos.
4. Elige y justifica la prueba, formula las hipótesis bilaterales con alfa de 0.05, reporta la diferencia promedio nuevo menos actual, su intervalo del 95 % y el p-valor. En el informe, decide qué respalda el intervalo frente al criterio de ahorrar al menos cuatro minutos en promedio. Señala una limitación propia de practicar con pedidos controlados.

Ejecuta `py 167_evaluacion.py` desde Unidad 7.

- ¿Qué vínculo perderías si ordenaras ambas listas por separado antes de analizarlas?
- ¿Qué evidencia cambió entre el 166 y la variante para la decisión sobre los cuatro minutos?
