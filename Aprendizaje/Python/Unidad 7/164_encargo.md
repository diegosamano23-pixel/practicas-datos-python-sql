# Ejercicio 164. Confusión y causalidad

Una asociación es una diferencia o patrón que observamos en los datos. Una afirmación causal dice qué cambiaría al intervenir. Un factor de confusión es una causa común que influye tanto en la exposición que comparamos como en el resultado. [Hernán y Robins, Causal Inference: What If, capítulo 7](https://c3po.media.mit.edu/wp-content/uploads/sites/45/2015/12/hernanrobins_v1.10.30.pdf).

## Ejemplo y sintaxis

Un equipo asigna casos complejos a soporte especializado. Los casos complejos también tardan más en resolverse. Si soporte especializado muestra un promedio mayor, la complejidad puede explicar parte o toda la diferencia.

```mermaid
flowchart LR
    C["Complejidad del caso"] --> G["Equipo asignado"]
    C --> T["Tiempo de resolución"]
```

Abre un bloque de Markdown con tres acentos graves seguidos de `mermaid` y ciérralo con tres acentos graves. `flowchart LR` ordena el dibujo de izquierda a derecha. Cada identificador nombra un nodo y el texto entre corchetes es su etiqueta. `-->` indica una influencia causal supuesta, desde la causa hacia su efecto. El diagrama muestra las dos influencias de la complejidad. Puedes escribirlo en Markdown sin instalar paquetes. Si tu visor muestra el bloque como texto, también puedes representar las relaciones con flechas de texto. [Mermaid, sintaxis de diagramas](https://mermaid.js.org/syntax/flowchart.html).

Para obtener un promedio global, reutiliza la media ponderada. Si hay 3 casos de 10 minutos en promedio y 7 casos de 20 minutos en promedio, el cálculo es `(3 * 10 + 7 * 20) / (3 + 7)` y da 17 minutos. Puedes hacer el cálculo con Python básico o calculadora.

## Tu práctica

Una empresa probó un método nuevo de entrega sin asignarlo al azar. Lo usó sobre todo en zonas cercanas. Las zonas lejanas suelen requerir más tiempo.

| Método | Zona | Entregas | Promedio (minutos) |
| --- | --- | ---: | ---: |
| Actual | Cercana | 20 | 20 |
| Actual | Lejana | 80 | 50 |
| Nuevo | Cercana | 80 | 20 |
| Nuevo | Lejana | 20 | 50 |

1. Crea `164_confusion_causalidad.md`. Dibuja las dos flechas del factor de confusión usando zona, método asignado y tiempo. Explica con una frase qué representa cada flecha en este caso.
2. Reporta el promedio global de cada método, ponderando por el número de entregas. Luego compara los métodos dentro de cada zona. Explica qué cambia entre el resultado global y la comparación por zona.
3. Escribe una conclusión que separe el patrón observado de una afirmación causal. Retoma el diseño A/B del 162 y describe cómo asignarías los métodos al azar dentro de cada zona, si ambos métodos se pueden aplicar allí.

- ¿Qué hace que la zona sea un factor de confusión?
- ¿Por qué comparar los promedios globales no basta para atribuir la diferencia al método?
