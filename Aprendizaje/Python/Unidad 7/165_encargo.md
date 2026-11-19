# Ejercicio 165. Regresión estadística inicial

La regresión lineal simple ajusta una recta para describir cómo cambia una variable de respuesta y con una variable explicativa x. En el método de mínimos cuadrados, el ajuste minimiza la suma de los residuos al cuadrado. Un residuo es el valor observado menos el valor ajustado. Los residuos sirven para revisar en qué casos la recta queda arriba o abajo de los datos. [SciPy, linregress](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.linregress.html).

## Entorno y ejemplo

Usa NumPy y SciPy, los mismos paquetes de prácticas anteriores. Puedes comprobar los imports desde PowerShell en Unidad 7.

```powershell
py -c "import numpy; from scipy.stats import linregress; print('Importaciones correctas')"
```

Si faltan paquetes, usa `py -m pip install numpy scipy`. Si tienes un entorno virtual activado, usa `python` en la comprobación, instalación y ejecución.

En este ejemplo, x es el número de páginas y y es el tiempo de revisión en minutos. Los elementos con la misma posición forman una observación.

```python
import numpy as np
from scipy.stats import linregress

paginas = np.array([1, 2, 3])
minutos = np.array([4, 5, 9])
ajuste = linregress(paginas, minutos)

estimados = ajuste.intercept + ajuste.slope * paginas
residuos = minutos - estimados

print(ajuste.intercept, ajuste.slope)
print(estimados)
print(residuos)
```

`linregress(x, y)` recibe dos arreglos de la misma longitud y devuelve un objeto con los coeficientes. `.slope` es la pendiente y `.intercept` es el valor de la recta cuando x vale 0. En el ejemplo la pendiente es 2.5 minutos por página y el intercepto es 1 minuto. NumPy aplica la fórmula a cada elemento y obtiene los tiempos ajustados `[3.5, 6, 8.5]`. Al restarlos de los observados se obtienen los residuos `[0.5, -1, 0.5]`. El −1 indica que para dos páginas la recta estimó un minuto más que el observado.

## Tu práctica

1. Crea `165_regresion_lineal.py`. Usa distancias en km `[1, 2, 3, 4, 5, 6, 7, 8]` y tiempos de entrega en minutos `[12, 14, 16, 17, 19, 23, 28, 34]`. Ajusta una recta y muestra la pendiente en minutos por km y el intercepto en minutos.
2. Calcula los tiempos ajustados y residuos para las ocho entregas. Presenta por fila distancia, tiempo observado, estimado y residuo. Puedes recorrer los arreglos de igual tamaño con `zip`, que entrega una tupla con un elemento de cada arreglo. Redondea solo al mostrar.
3. Mira los signos de los residuos en distancias cortas, intermedias y largas. Describe si ves algún patrón y qué te sugiere sobre el ajuste. Enuncia la pendiente como asociación estimada, aplicando lo revisado sobre causalidad en el 164.

Ejecuta `py 165_regresion_lineal.py` desde Unidad 7.

- ¿Qué representa la pendiente y qué unidades tiene?
- Si un residuo es positivo, ¿la recta se quedó corta o estimó de más? ¿Qué patrón ves en los residuos?
