# Ejercicio 158. Asociación entre categorías

Una tabla de contingencia cuenta observaciones para cada combinación de dos variables categóricas. La prueba chi-cuadrado de independencia compara esos conteos observados con los esperados si las dos variables fueran independientes. Para una celda, el conteo esperado es el total de su fila multiplicado por el total de su columna y dividido entre el total general. [NIST, prueba de independencia](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/chistest.htm).

Por ejemplo, si el 30 % de 200 pedidos lleva regalo y 80 pedidos son para recoger en tienda, bajo independencia esperaríamos 24 pedidos para recoger con regalo. La proporción general del 30 % se aplica a los 80 pedidos de ese grupo.

## Preparar el entorno

`ttest_ind` del ejercicio 156 y `chi2_contingency` de esta práctica son funciones de `scipy.stats`. El paquete que se instala se llama `scipy`. Este ejercicio también usa `numpy`.

Desde PowerShell en Unidad 7, si vas a ejecutar el ejercicio con `py`, comprueba los imports así.

```powershell
py -c "from scipy.stats import chi2_contingency; import numpy; print('Importaciones correctas')"
```

Si falla porque falta alguno de los paquetes, instala con el mismo Python y repite la comprobación.

```powershell
py -m pip install numpy scipy
```

Si estás usando el entorno virtual de la carpeta `Aprendizaje/Python`, puedes usar su intérprete directamente desde Unidad 7.

```powershell
..\.venv\Scripts\python.exe -m pip install numpy scipy
..\.venv\Scripts\python.exe 158_asociacion_categorias.py
```

Si ya activaste ese entorno, `python -m pip install numpy scipy` y `python 158_asociacion_categorias.py` usan el intérprete activo. [Python, instalación de paquetes](https://docs.python.org/3/installing/index.html).

## Ejemplo de sintaxis con pedidos y regalos

```python
import numpy as np
from scipy.stats import chi2_contingency

# Filas: recogida, envío. Columnas: con regalo, sin regalo.
observados = np.array([[30, 50], [30, 90]])
resultado = chi2_contingency(observados)

print(resultado.expected_freq)
print(resultado.statistic, resultado.dof, resultado.pvalue)

mascara = resultado.expected_freq >= 5
print(mascara.all())
```

- `np.array` transforma la lista de listas en una matriz. Cada lista interior forma una fila. Pasa únicamente los conteos de las celdas.
- `from scipy.stats import chi2_contingency` trae la función desde el módulo de estadística de SciPy. La llamada recibe la matriz y devuelve un resultado con varios atributos.
- `resultado.expected_freq` tiene la misma forma y el mismo orden de filas y columnas que la entrada. En el ejemplo sus filas son `[24, 56]` y `[36, 84]`. Los atributos `.statistic`, `.dof` y `.pvalue` contienen el estadístico, los grados de libertad y el p-valor.
- `>= 5` compara cada celda esperada y produce una matriz de booleanos. `.all()` da `True` cuando todas las celdas pasan la condición. Aquí da `True`. [SciPy, chi2_contingency](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html).

## Tu práctica

| Canal | Resuelto al primer contacto | No resuelto al primer contacto |
| --- | ---: | ---: |
| Mostrador | 72 | 48 |
| Web | 48 | 52 |
| Teléfono | 30 | 50 |

1. Crea `158_asociacion_categorias.py`. Usa la tabla de conteos como matriz NumPy de 3 × 2. Supón una muestra aleatoria de casos independientes, cada uno contado una sola vez. Escribe en comentarios H₀ y H₁ para evaluar la asociación entre el canal y la resolución al primer contacto. Fija el nivel de significancia en 0.05.
2. Importa `chi2_contingency` desde `scipy.stats` y aplica la función a la matriz. Guarda el resultado. Muestra los conteos observados y `resultado.expected_freq` conservando el orden de las categorías. Muestra `resultado.statistic`, `resultado.dof` y `resultado.pvalue`. [SciPy, chi2_contingency](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.chi2_contingency.html).
3. Reutiliza las máscaras de NumPy. Comprueba con `.all()` si cada conteo esperado es de al menos 5, la regla práctica de este ejercicio. Si se cumple, compara el p-valor sin redondear con 0.05 e interpreta la evidencia de asociación. Si falla, informa que la aproximación requiere revisión antes de interpretar el p-valor.

Ejecuta `py 158_asociacion_categorias.py` desde Unidad 7.

- ¿Qué significa el conteo esperado de la celda de mostrador y resuelto al primer contacto?
- Si el p-valor es menor que 0.05, ¿qué concluyes sobre la asociación? ¿Te dice la prueba por sí sola qué canal o celda explica la diferencia?
