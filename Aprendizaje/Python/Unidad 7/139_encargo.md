# Ejercicio 139: covarianza y correlación

Estado: En proceso. El alumno crea139_covarianza_correlacion.py. Reutiliza NumPy, matrices e índices, funciones, diccionarios y presentación. No se exigen cálculos a mano; los ejemplos de referencia los aporta el docente.

## Explicación previa

Ahora relacionamos dos variables numéricas, no dos segmentos. x[i] e y[i] deben describir el mismo caso: conservar parejas y no ordenar cada serie por separado.

Covarianza poblacional = suma((x-media_x)*(y-media_y))/n. Compara cómo se desvían juntas respecto de sus medias. Signo positivo: tienden a desviarse hacia el mismo lado; negativo: hacia lados opuestos. Sus unidades son unidad_x*unidad_y y magnitud depende de escala, por lo que no tiene rango fijo-1a1.

Correlación de Pearson = covarianza/(desviacion_x*desviacion_y). Es adimensional y está entre-1y1. Signo indica dirección; magnitud, fuerza LINEAL: cercanía a+1/-1 para asociación lineal fuerte, cercanía a0 para poca asociación lineal. Cero no demuestra ausencia de cualquier relación: una curva enU puede dar0. Una variable constante hace indefinido el cociente, no r=0; no se pide implementar ese caso en esta práctica porque las entradas dadas tienen variación.

Ejemplo distinto de los casos del encargo:

```python
import numpy as np

x = np.array([2, 4, 6])
y = np.array([5, 10, 15])
matriz_cov = np.cov(x, y, ddof=0)
matriz_corr = np.corrcoef(x, y)
print(matriz_cov[0, 1])  # 6.6667 aproximadamente
print(matriz_corr[0, 1])  # 1.0: y=2.5*x
```

Ambas matrices son2x2, describen dos variables. Diagonal de covarianza contiene varianzas y fuera de diagonal covarianza entre variables; diagonal de correlación compara cada variable consigo misma y da1 para estos datos. Extraer[0,1] permite obtener relación entre x e y. ddof=0 solicita denominador n; no omitirlo si se pide esta covarianza. No añadir ddof a corrcoef, que no lo necesita aquí.

Una asociación lineal fuerte no demuestra causalidad. Los datos son artificiales sin unidades de negocio; no son evidencia empírica ni predictor validado.

## Actividad

```python
casos = [
    {"nombre": "Positiva", "x": [1, 2, 3, 4, 5], "y": [12, 15, 18, 20, 25]},
    {"nombre": "Negativa", "x": [1, 2, 3, 4, 5], "y": [30, 27, 24, 20, 17]},
    {"nombre": "Curva", "x": [-2, -1, 0, 1, 2], "y": [4, 1, 0, 1, 4]},
]
```

Todas las parejas son válidas, de igual longitud, con variación y sin ausentes. No hace falta construir validación genérica.

1. Escribe analizar_relacion(x,y). Devuelve diccionario con covarianza y correlacion usando np.cov(...,ddof=0)[0,1] y np.corrcoef(...)[0,1]. No imprime dentro.
2. Recorre los casos y muestra nombre, series originales, covarianza y correlación con cuatro decimales. Para el primer caso muestra además ambas matrices2x2 para identificar de dónde salen los resultados. No llamar a la correlación un porcentaje ni imprimir solo toda la matriz como si fuera un coeficiente.
3. Para Curva muestra también los pares originales. Puedes usar índices o zip(x,y): zip recorre en paralelo elementos de la misma posición y produce parejas, por ejemplo list(zip([1,2],[5,8])) da[(1,5),(2,8)]. Elige la forma que ya entiendas; no necesitas convertirlo en un requisito nuevo de programación.
4. Explica por escrito (comentarios o respuesta del chat) la dirección y fuerza lineal de los dos primeros casos. Para Curva reconoce que y=x² aunque Pearson quede en0; no concluir que no existe relación. No se solicita gráfico obligatorio ni cálculo manual, archivos o tests extra.

Desde Unidad7:

```powershell
py 139_covarianza_correlacion.py
```

## Preguntas de comprensión

1. Si r está cerca de-1, ¿la relación lineal es débil o fuerte y qué indica su signo?
2. En Curva, ¿por qué r=0 no significa ausencia de cualquier relación?
3. ¿Una correlación alta demuestra que x causa y? ¿Por qué no basta observar que se mueven juntos?

Fuentes oficiales: [np.cov](https://numpy.org/doc/stable/reference/generated/numpy.cov.html), [np.corrcoef](https://numpy.org/doc/stable/reference/generated/numpy.corrcoef.html), verificadas3noviembre2026. Revisar resultados y comprensión antes140.
