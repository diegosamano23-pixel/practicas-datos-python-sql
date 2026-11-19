# Ejercicio 132: matrices y dimensiones

Estado: En proceso. Reutiliza la fórmula del ejercicio 131 con varios envíos en una sola operación. El alumno crea 132_matrices_dimensiones.py; no se modifica su ejercicio anterior.

## Explicación previa

Una matriz es un arreglo de dos dimensiones, filas y columnas. Cada fila será un envío y las columnas serán distancia en km y número de paquetes. Una matriz con n filas y p columnas tiene shape (n,p), mientras ndim es 2.

El producto matriz-vector calcula el producto punto de cada fila con los mismos coeficientes. (n,p) @ (p,) devuelve (n,): una estimación por envío. Deben coincidir cantidad y orden de columnas con los coeficientes. Esta práctica usa coeficientes como vector 1D, no matriz columna.

Ejemplo distinto de los casos de la actividad:

```python
import numpy as np

matriz = np.array([[4, 6], [2, 8]])
coeficientes = np.array([2, 0.5])
base = 5
estimaciones = matriz @ coeficientes + base
print(estimaciones)  # [16. 13.]
print(matriz.shape)  # (2, 2)
print(estimaciones.shape)  # (2,)
```

Primera fila: 4*2+6*0.5+5=16 minutos. Segunda: 2*2+8*0.5+5=13 minutos. @ hace producto matriz-vector; np.dot con estos arrays 2D y 1D da lo mismo. * multiplica por elemento y no suma las contribuciones. Añadir base suma 5 a cada estimación, sin mezclar envíos.

El vector de coeficientes tiene unidades [min/km,min/paquete] y la base está en minutos. Sigue siendo una estimación ilustrativa: coeficientes inventados, sin entrenamiento ni validación real.

## Actividad

Usa los envíos del ejercicio 131, ahora en una matriz:

```python
matriz_envios = np.array([
    [3, 4],  # A
    [6, 2],  # B
    [0, 0],  # C
])
coeficientes = np.array([2, 0.5])
base = 5
```

1. Antes de calcular, escribe como comentarios las formas que esperas para matriz, coeficientes y resultado. Comprueba después con shape; muestra también ndim de la matriz.
2. Escribe estimar_tiempos(matriz, coeficientes, base). Devuelve las estimaciones de todas las filas con una sola operación matriz-vector y la base. No calcules envío por envío dentro de un for ni sumes todos los tiempos en un solo total. Las entradas proporcionadas tienen forma válida: no se pide construir validación de cualquier matriz arbitraria.
3. Muestra cada envío y su estimación ilustrativa en minutos con dos decimales; puedes usar for para presentar los resultados. Comprueba que coinciden con lo calculado en 131, sin necesidad de importar el archivo anterior.
4. Crea una segunda matriz con las mismas tres filas y una cuarta fila D: [8,6]. Repite la llamada y muestra la nueva forma del resultado. Calcula manualmente D antes de comprobarlo con NumPy. No hace falta aprender np.append/concatenate para esto: puedes escribir la segunda matriz con sus cuatro filas.

No se pide entrenamiento, CSV, gráficos ni pruebas automáticas nuevas. No instalar paquetes: py ya puede importar NumPy según comprobación del ejercicio anterior.

Desde Unidad 7:

```powershell
py 132_matrices_dimensiones.py
```

## Preguntas de comprensión

1. ¿Qué representan las filas y las columnas de tu matriz?
2. Si añades un cuarto envío y conservas dos características, ¿cambian los coeficientes necesarios o solo el número de resultados? Indica las formas.
3. ¿Por qué no serviría un vector de tres coeficientes para una matriz que tiene dos columnas?

Pendiente revisión de código y comprensión antes del ejercicio 133.
