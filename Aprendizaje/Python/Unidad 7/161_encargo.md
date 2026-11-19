# Ejercicio 161. Comparaciones múltiples

Una familia de pruebas es el conjunto de comparaciones que se interpretan juntas para tomar una decisión. Un falso positivo ocurre cuando se rechaza una hipótesis nula verdadera. Si todas las hipótesis nulas son verdaderas y las m pruebas son independientes, cada una con probabilidad de falso positivo igual a alfa, la probabilidad de al menos un falso positivo es 1 − (1 − alfa)^m. El término (1 − alfa)^m es la probabilidad de que ninguna falle.

Bonferroni divide el nivel global entre el número de pruebas de la familia. Si cada prueba es válida, la suma de sus probabilidades de falso positivo queda acotada por el nivel global, incluso cuando las pruebas están relacionadas. [NIST, método de Bonferroni](https://itl.nist.gov/div898/handbook/prc/section4/prc473.htm).

## Entorno y ejemplo

Esta práctica usa Python básico y no requiere instalar paquetes. Para dos comparaciones con nivel global de 0.05, el límite por prueba es 0.025.

```python
p_valores = {"Grupo X": 0.020, "Grupo Y": 0.040}
alfa_global = 0.05
alfa_por_prueba = alfa_global / len(p_valores)

for grupo, p in p_valores.items():
    rechazar = p <= alfa_por_prueba
    print(grupo, p, rechazar)
```

`len` cuenta las claves del diccionario. `.items()` entrega pares de clave y valor. El `for` coloca la clave en `grupo` y el valor en `p`. La comparación devuelve un booleano. En este ejemplo, solo el Grupo X pasa el umbral ajustado.

## Tu práctica

1. Crea `161_comparaciones_multiples.py`. Supón que se hicieron 1, 5 o 20 pruebas independientes. En cada escenario todas las hipótesis nulas son verdaderas y cada prueba tiene 5 % de probabilidad de falso positivo. Recorre los tres tamaños con un `for` y muestra, en porcentaje, el riesgo de al menos un falso positivo sin ajuste. Usa `**` para elevar a una potencia.
2. En un caso separado se planearon cinco comparaciones de una misma métrica entre un método nuevo y el actual, una por sucursal. Sus p-valores son Norte 0.004, Sur 0.012, Centro 0.033, Este 0.041 y Oeste 0.280. Guárdalos en un diccionario. Calcula el umbral por prueba de Bonferroni para un nivel global de 0.05. Incluye todas las pruebas planificadas al contar la familia.
3. Muestra por sucursal el p-valor y si rechazarías la nula con el umbral original de 0.05 y con el ajustado. Usa los valores completos para decidir e indica cuántas pasan con cada umbral.

Ejecuta `py 161_comparaciones_multiples.py` desde Unidad 7. Si estás usando un entorno virtual activado, usa `python` en lugar de `py`.

- ¿Por qué la fórmula para al menos un falso positivo empieza por uno menos la probabilidad de que ninguno ocurra?
- ¿Por qué se divide entre las cinco pruebas planificadas, aunque algunas tengan un p-valor grande?
