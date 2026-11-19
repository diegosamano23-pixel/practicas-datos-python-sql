# Ejercicio 138: comparaciones entre segmentos

Estado: En proceso. El alumno crea138_comparar_segmentos.py. Reutiliza funciones, listas de diccionarios, acumuladores, media ponderada, mediana y dispersión. Usa statistics de biblioteca estándar; no requiere instalación ni archivos de datos externos.

## Explicación previa

Segmento significa grupo de observaciones que comparte una característica relevante: zona cercana o lejana en los envíos. n es el número de observaciones en cada grupo. Composición significa qué proporción de los casos pertenece a cada segmento. Las medias globales mezclan los segmentos según esa composición.

Ejemplo distinto: centros X e Y tienen media20min en cercana y60min en lejana. X recibe90% de envíos cercanos y10% lejanos: media global24min. Y recibe10% cercanos y90% lejanos: media global56min. Esa diferencia global aparece aunque los tiempos medios dentro de cada zona sean iguales.

```python
print(0.9 * 20 + 0.1 * 60)  # 24.0
print(0.1 * 20 + 0.9 * 60)  # 56.0
```

Para recuperar la media global real desde resúmenes se usa suma(media_grupo*n_grupo)/suma(n_grupo). No promediar medias sin pesos cuando los tamaños difieren. Media, mediana, desviación y n aportan información complementaria.

Otra pregunta es cómo se comparan con una composición común: aplicar50% cercana y50% lejana a cada centro. En el ejemplo, ambos darían0.5*20+0.5*60=40min. Esto es un escenario ponderado de comparación, no la media observada de cada empresa. Comparar segmentos no elimina todos los posibles factores distintos ni demuestra que una empresa cause tiempos menores.

## Actividad

```python
grupos = [
    {"empresa": "A", "zona": "Cercana", "tiempos": [10, 12, 14, 10, 12, 14]},
    {"empresa": "A", "zona": "Lejana", "tiempos": [28, 32]},
    {"empresa": "B", "zona": "Cercana", "tiempos": [6, 10]},
    {"empresa": "B", "zona": "Lejana", "tiempos": [26, 28, 30, 26, 28, 30]},
]
```

Cada número es un envío distinto y su tiempo en minutos. Todas las listas son no vacías y tienen datos válidos. Los datos son didácticos, no observaciones de empresas reales.

1. Escribe resumir_grupo(tiempos). Devuelve diccionario con n, media, mediana y desviacion_estandar, usando len y statistics.mean/median/pstdev. Cálculo separado de impresión. Muestra estos resultados para los cuatro grupos, identificando empresa y zona. n se expresa en envíos; el resto en minutos con dos decimales.
2. Calcula la media global observada de cada empresa combinando sus dos grupos. Usa n como peso, según media ponderada. Muestra también total de envíos y cuántos corresponden a cada zona, para ver la composición. No hace falta una función adicional si puedes reutilizar los resúmenes y acumuladores. No cambies ni excluyas listas originales.
3. Calcula para cada empresa una media con mezcla común50% cercana y50% lejana. Identifica ese resultado como «Comparación50/50», separado de la media global observada. Los pesos comunes suman1. No llamarlo promedio real ni afirmar que esas proporciones fueron observadas.
4. Por preferencia de Diego del 3 de noviembre, los cálculos manuales no son una entrega obligatoria: el docente añade los de A como referencia identificada al final del archivo. Diego explica por escrito (en comentarios o en la revisión del chat) la comparación global, por zona y50/50 y qué conclusión sería engañosa si solo mirara el global. No se pide una recomendación comercial definitiva ni inferir a futuros envíos. La comprensión revisada en el chat es evidencia suficiente sin exigir una segunda copia del comentario.

Puedes usar for para todas estas operaciones. No se solicitan gráficos, pandas, pruebas automáticas nuevas ni validación de otras entradas. No se requiere aprender un método de agrupación nuevo; los grupos ya están dados.

Desde Unidad7:

```powershell
py 138_comparar_segmentos.py
```

## Preguntas de comprensión

1. ¿Por qué puede una empresa tener menor tiempo medio en cada zona y mayor media global?
2. ¿Por qué el número de envíos de cada grupo debe usarse como peso para calcular la media global observada?
3. ¿La comparación50/50 es la media real observada de cada empresa? ¿Qué permite examinar al usar los mismos pesos?

Pendiente revisión de código/resultados y comprensión antes139, covarianza y correlación.
