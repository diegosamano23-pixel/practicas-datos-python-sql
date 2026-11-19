# Ejercicio 136: varianza y desviación estándar

Estado: En proceso. El alumno crea 136_varianza_desviacion.py. Refuerza media, diferencias al cuadrado del ejercicio133, funciones, diccionarios y unidades. Usa statistics estándar; no instalar paquetes.

## Explicación previa

Dispersión significa qué tan separados están los valores. Dos lotes pueden tener igual media y distinta variabilidad. Para esta actividad tratamos cada lista como el lote completo que queremos describir, no una muestra con la que inferimos sobre otros envíos.

Varianza poblacional = suma((valor-media)²)/n.

1. Calculamos media.
2. Restamos media a cada valor.
3. Elevamos cada diferencia al cuadrado, para que positivos y negativos no se cancelen.
4. Sumamos los cuadrados y dividimos entre número de observaciones.

Desviación estándar poblacional = raíz cuadrada de la varianza. Es raíz de una media de cuadrados, no la media de distancias absolutas. Si el dato está en minutos, la varianza está en min² y la desviación estándar en min. No es una garantía de que todos los tiempos estén dentro de media±desviación.

Ejemplo distinto: tiempos[2,4,6], media4; diferencias[-2,0,2]; cuadrados[4,0,4]; suma8. Varianza8/3≈2.6667min²; desviación≈1.6330min.

```python
import statistics

ejemplo = [2, 4, 6]
print(statistics.mean(ejemplo))
print(statistics.pvariance(ejemplo))
print(statistics.pstdev(ejemplo))
```

pvariance y pstdev corresponden a las fórmulas poblacionales explicadas, con denominador n. variance y stdev son versiones muestrales con n-1; no usar estas últimas para el cálculo solicitado. Más adelante estudiaremos con detalle población/muestra e inferencia. Si todos los datos son iguales, las diferencias son cero y también la varianza/desviación.

## Actividad

```python
lotes = {
    "A": [18, 20, 20, 22],
    "B": [10, 20, 20, 30],
    "C": [20, 20, 20, 20],
}
```

Todos son tiempos en minutos; cada lista tiene datos válidos y no está vacía.

1. Calcula manualmente para A: media, diferencias, diferencias cuadradas, varianza y desviación estándar. Escribe esos pasos como comentarios en el archivo; puedes usar calculadora para la raíz.
2. Escribe resumir_dispersion(tiempos). Devuelve diccionario con media, varianza y desviacion_estandar usando statistics.mean, statistics.pvariance y statistics.pstdev. No imprime dentro.
3. Recorre lotes, llama a tu función y muestra nombre de lote y resultados con cuatro decimales. Etiquetas obligatorias: media en min, varianza en min² y desviación estándar en min. No redondees dentro de la función: formato solo al imprimir.
4. Escribe un comentario comparando A y B: cuál tiene mayor dispersión y qué información añade frente a mirar solamente las medias. Explica también qué representa desviación0 de C; no la sustituyas por None.

No se solicitan tests extra, gráficos, listas vacías, validación de cualquier entrada ni inferencia sobre tiempos futuros.

Desde Unidad7:

```powershell
py 136_varianza_desviacion.py
```

## Preguntas de comprensión

1. ¿Cómo pueden A y B tener la misma media y diferente desviación estándar?
2. ¿Por qué la varianza queda en min² y la desviación estándar vuelve a min?
3. En C, ¿por qué desviación0 es un resultado válido y no No calculable?

Pendiente revisar código y respuestas antes137, cuantiles e intervalo intercuartílico.
