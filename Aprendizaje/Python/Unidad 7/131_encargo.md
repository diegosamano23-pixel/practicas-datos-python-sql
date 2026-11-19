# Ejercicio 131: vectores y producto punto

Estado: En proceso. Refuerza arrays NumPy de la unidad 6, shape, multiplicación por elemento, funciones, listas de diccionarios y unidades. El alumno escribe su solución en 131_vectores_producto_punto.py.

## Explicación previa y ejemplo distinto

Un vector es una colección ordenada de números. [4, 6] puede representar 4 km y 6 paquetes de un envío, siempre que se documente ese orden. En NumPy, shape (2,) significa un eje con dos elementos, no dos dimensiones.

El producto punto de dos vectores de igual longitud multiplica posiciones correspondientes y suma: [4,6] con [2,0.5] produce 4*2 + 6*0.5 = 11. El operador * en arrays produce [8,3], mientras np.dot devuelve 11.

Una característica o feature describe un caso, como distancia. Un coeficiente multiplica esa característica. El intercepto es un término fijo que se suma al resultado. En el ejemplo:

tiempo_estimado = 5 + distancia_km*2 + paquetes*0.5

5 son minutos base; 2 tiene unidad min/km y 0.5 min/paquete. Cada multiplicación resulta en minutos y por eso se pueden sumar. Los coeficientes son inventados para practicar una fórmula, no aprendidos con datos reales.

```python
import numpy as np

datos = np.array([4, 6])
coeficientes = np.array([2, 0.5])
print(datos.shape)  # (2,)
print(datos * coeficientes)  # [8. 3.]
print(np.dot(datos, coeficientes))  # 11.0
print(5 + np.dot(datos, coeficientes))  # 16.0 minutos
```

No cambiar el orden de un vector sin reordenar el otro: se aplicaría el coeficiente a la característica equivocada. Esta suma con intercepto es la base de un modelo lineal de predicción, pero aquí todavía no estamos entrenando machine learning ni garantizando tiempos reales.

## Actividad

Usa estos datos, con el mismo supuesto de 5 minutos base y coeficientes [2, 0.5]:

```python
envios = [
    {"envio": "A", "distancia_km": 3, "paquetes": 4},
    {"envio": "B", "distancia_km": 6, "paquetes": 2},
    {"envio": "C", "distancia_km": 0, "paquetes": 0},
]
```

1. Calcula manualmente el tiempo de cada envío antes de programar. Son datos válidos y no negativos; no se requiere input ni validar otros formatos.
2. Escribe estimar_tiempo(datos, coeficientes, base). Recibe dos vectores NumPy unidimensionales de igual longitud y el término base; devuelve la suma de base y producto punto. No debe imprimir dentro: separa cálculo y presentación.
3. Recorre la lista. Para cada envío crea un vector en orden [distancia_km, paquetes], llama a tu función y muestra identificador, entradas con unidades y «Estimación ilustrativa: ... minutos» con dos decimales.
4. Para el envío A muestra también shape del vector, los productos por elemento y su producto punto sin base, para distinguir las operaciones. Calcula todo desde los vectores, no escribas resultados fijos.

No se pide entrenamiento, matrices, archivos, gráficos ni unittest en esta práctica.

## Ejecución

Se comprobó que el Python seleccionado por py en esta revisión puede importar NumPy 2.5.0. No se instaló ni actualizó ningún paquete ni se creó un entorno. Desde Unidad 7:

```powershell
py 131_vectores_producto_punto.py
```

Si cambias de intérprete, NumPy debe estar disponible en ese intérprete; que exista en otro entorno no garantiza que esté en el elegido.

## Preguntas de comprensión

1. ¿Qué diferencia hay entre datos * coeficientes y np.dot(datos, coeficientes)?
2. ¿Por qué deben coincidir el orden de características y el de sus coeficientes?
3. Con distancia y paquetes en cero, ¿por qué la fórmula todavía devuelve un tiempo positivo?

Revisión de resultados y comprensión pendiente; no acreditar predicción validada ni entrenamiento real por completar esta práctica.
