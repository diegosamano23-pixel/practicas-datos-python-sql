# Ejercicio 137: cuantiles e intervalo intercuartílico

Estado: En proceso. El alumno crea137_cuantiles_iqr.py. Refuerza NumPy, mediana, funciones que devuelven diccionarios, condiciones y conservación de datos. No se edita ni elimina ningún dato real.

## Explicación previa

Un cuantil es un punto de referencia en los datos ordenados asociado a una proporción. Percentiles usan0a100 y np.quantile proporciones0a1. Cuartiles: Q1(25%), Q2(50%,mediana), Q3(75%). No afirmar porcentajes exactos de filas a cada lado cuando hay pocos datos o empates.

Fijamos method="linear": NumPy puede interpolar entre observaciones vecinas y el cuartil no necesita aparecer en la lista. Otros métodos pueden dar valores distintos con pocos datos; no cambiarlos sin indicarlo.

IQR=Q3-Q1 mide amplitud central y conserva unidad. La regla de revisión calcula límite_inferior=Q1-factor*IQR y límite_superior=Q3+factor*IQR. Señala solo valores menores al inferior o mayores al superior. Igualdad al límite no se marca. Factor1.5 es un criterio común; factor3 ensancha límites. Una señal pide revisión, no demuestra error ni ordena eliminar.

Ejemplo distinto de la actividad:

```python
import numpy as np

ejemplo = np.array([10, 20, 30, 40, 50])
q1, q2, q3 = np.quantile(ejemplo, [0.25, 0.5, 0.75], method="linear")
iqr = q3 - q1
print(q1, q2, q3)  # 20,30,40 minutos
print(iqr)  # 20 minutos
print(q1 - 1.5 * iqr, q3 + 1.5 * iqr)  # -10,70 minutos
```

Un límite inferior negativo puede surgir de esta regla aunque todos los tiempos sean positivos. Es un umbral de revisión, no una regla de negocio para aceptar tiempos negativos.

## Actividad

```python
tiempos = np.array([10, 12, 12, 14, 16, 18, 28, 40])  # minutos
```

Todos los datos son numéricos válidos, lista no vacía. No hay que excluir ninguno de la fuente ni transformar las señales en rechazos definitivos.

1. Obtén Q1,Q2,Q3 con np.quantile y method="linear". Con Q1/Q3 obtenidos, calcula a mano IQR y límites para factor1.5; deja estos cálculos como comentarios. No se pide implementar desde cero el algoritmo de interpolación.
2. Escribe resumir_iqr(tiempos,factor). Devuelve diccionario con q1,q2,q3,iqr,limite_inferior,limite_superior y atipicos. atipicos contiene todos los valores estrictamente fuera de los límites; conserva el array original. Puedes usar máscara NumPy con | y cada condición entre paréntesis, como en unidad6, o recorrer y reunir señales en una lista.
3. Llama a tu función con factor1.5 y factor3 sobre el mismo array original. Muestra factor, cuartiles, IQR, límites y valores señalados. Los valores numéricos y umbrales están en minutos; presenta dos decimales. Una lista vacía de señales significa que ninguno cruzó esos límites; no significa que no hubiera datos.
4. Muestra tiempos al final para comprobar que sigue completo y escribe un comentario interpretando el cambio de señales entre factores. No se solicita gráfico, CSV, tests extra ni casos arbitrarios vacíos.

Desde Unidad7:

```powershell
py 137_cuantiles_iqr.py
```

## Preguntas de comprensión

1. ¿Qué mide IQR y qué unidad tiene aquí?
2. ¿Por qué pueden cambiar las señales al usar factor3 si los datos son exactamente los mismos?
3. ¿Un valor fuera de los límites es automáticamente un error que deba eliminarse? ¿Y uno igual al límite se marca con la regla que usamos?

Fuentes: [NumPy](https://numpy.org/doc/stable/reference/generated/numpy.quantile.html) y [NIST](https://www.itl.nist.gov/div898/handbook/prc/section1/prc16.htm), verificadas3noviembre2026. Se conserva el método NumPy lineal; no mezclar con convenio de cuartiles del ejemplo NIST.

Pendiente revisar código/resultados y comprensión antes138.
