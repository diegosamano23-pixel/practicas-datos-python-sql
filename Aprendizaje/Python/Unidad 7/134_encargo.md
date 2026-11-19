# Ejercicio 134: media, mediana y moda

Estado: En proceso. El alumno crea 134_media_mediana_moda.py. Refuerza listas, copia, funciones con return de diccionario y presentación separada. Usa statistics de Python estándar, sin instalaciones.

## Explicación previa

Las medidas de tendencia central describen un centro o valor representativo del conjunto según la pregunta:
- Media aritmética: suma/número de observaciones. Cada observación tiene igual peso aquí.
- Mediana: valor central de los datos ordenados; si hay número par, media de los dos centrales.
- Moda: valor o valores que aparecen con mayor frecuencia, no el número mayor.

Ejemplo distinto de la actividad: [4,6,6,8,16] minutos tiene media8, mediana6 y moda6. Con [4,6,8,16], mediana=(6+8)/2=7.

```python
import statistics

ejemplo = [4, 6, 6, 8, 16]
print(statistics.mean(ejemplo))  # 8
print(statistics.median(ejemplo))  # 6
print(statistics.multimode(ejemplo))  # [6]
```

multimode devuelve una lista porque puede haber empates entre varias modas. Si todos son distintos, devuelve todos: no hay uno que sea más frecuente. median se encarga del orden internamente, no tienes que modificar la lista para usarla. Las tres medidas están en la unidad original de los datos.

Un valor extremo puede mover mucho la media. La mediana es más resistente: no usa directamente la magnitud del extremo sino las posiciones centrales. Eso no la hace siempre mejor para cualquier objetivo. Un dato extremo no implica error: antes de excluirlo se investiga. Los cambios de esta práctica representan escenarios hipotéticos, no correcciones justificadas de datos reales.

## Actividad

```python
tiempos = [20, 22, 22, 24, 26]  # minutos, una observación por envío
```

1. Calcula manualmente media, mediana y moda del conjunto antes de comprobarlas con código.
2. Escribe resumir_tiempos(tiempos). Devuelve un diccionario con claves media, mediana y modas, usando statistics.mean, statistics.median y statistics.multimode. No imprime dentro de la función. Las listas proporcionadas son numéricas y no vacías; no se pide resolver entradas arbitrarias.
3. Crea otro escenario copiando tiempos con .copy() y cambiando solo su último valor a120. No modifiques tiempos. Calcula y muestra ambos resúmenes con etiquetas, media/mediana dos decimales y unidad minutos; muestra todas las modas como lista y señala que son minutos. Muestra ambas listas para comprobar que conservaste la original. Compara por escrito en un comentario qué medida representa mejor el tiempo habitual de estos casos y por qué, sin excluir el120.
4. Usa también [10,10,20,20,30] con la misma función. Muestra el resumen completo y conserva ambas modas; no selecciones solo la primera.

No hace falta programar los algoritmos manuales de ordenación/conteo ni escribir pruebas automáticas o gráficos. No hay que actualizar archivos reales ni justificar que120 esté mal.

Desde Unidad7:

```powershell
py 134_media_mediana_moda.py
```

## Preguntas de comprensión

1. ¿Por qué cambiar26por120 afecta más a la media que a la mediana en este conjunto?
2. ¿Por qué multimode devuelve una lista en lugar de elegir un solo número?
3. ¿El tiempo de120minutos debe eliminarse solamente por ser muy distinto? ¿Qué harías antes de decidir?

Pendiente revisión de código y comprensión antes del ejercicio135, media ponderada.
