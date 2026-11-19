# Ejercicio 162. Diseño A/B

Una prueba A/B compara una versión de referencia (control) con una versión que introduce un cambio (tratamiento). Antes de ver los resultados se definen la pregunta, la unidad que se asigna al azar, la métrica principal y la regla de cierre. Una misma unidad conserva su grupo durante la prueba. [Microsoft Research, diseño antes del experimento](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/).

Por ejemplo, una biblioteca quiere probar dos versiones de un formulario de renovación. Asigna un formulario al azar a cada lector identificado. Si un lector vuelve mañana, conserva la versión asignada. La métrica puede ser la proporción de lectores asignados que completan al menos una renovación en las 24 horas posteriores a su asignación.

## Entorno y sintaxis

`Random` viene del módulo estándar `random`. No necesitas instalar paquetes. Prueba este reparto con cuatro lectores ficticios.

```python
from random import Random

lectores = [11, 12, 13, 14]
mezclados = lectores.copy()
generador = Random(7)
generador.shuffle(mezclados)

mitad = len(mezclados) // 2
grupo_a = mezclados[:mitad]
grupo_b = mezclados[mitad:]
print(grupo_a, grupo_b)
```

`.copy()` crea una lista aparte. `Random(7)` crea un generador con semilla fija para reproducir el ejemplo. `.shuffle()` modifica el orden de la lista que recibe. `//` hace división entera. Los cortes toman la primera mitad y lo que queda desde la mitad. El ejemplo imprime `[14, 12]` y `[11, 13]`. [Python, random.shuffle](https://docs.python.org/3.14/library/random.html#random.shuffle).

## Tu práctica

1. Crea `162_diseno_ab.py`. Una tienda quiere comparar su página actual de pago con otra que simplifica un paso. La población elegible son usuarios identificados que llegan a la página de pago. En comentarios antes del código, escribe qué cambiaría entre A y B, qué unidad se asignaría al azar y cómo conservarías su versión al volver.
2. Define una sola métrica principal de conversión a compra. Especifica el numerador, el denominador y una ventana de 24 horas desde la asignación. Para la práctica, fija de antemano un periodo de 14 días de incorporación y espera a que termine la ventana de los últimos asignados antes de analizar. Los 14 días son un supuesto del ejercicio. [Microsoft Research, monitoreo y duración](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/).
3. Simula la asignación con 20 identificadores únicos del 101 al 120 y semilla 42. Usa `list(range(101, 121))`, mezcla la lista y divídela en dos grupos iguales. Imprime ambos grupos y sus tamaños. Usa las mismas asignaciones durante toda la simulación. Esta práctica termina en el diseño y el reparto.

Ejecuta `py 162_diseno_ab.py` desde Unidad 7. Si tienes un entorno virtual activado, usa `python` en lugar de `py`.

- Si un mismo usuario entra tres veces, ¿en qué grupo queda y cuántas veces cuenta en el denominador?
- ¿Por qué conviene fijar la duración antes de observar la conversión?
