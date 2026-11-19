# Ejercicio 143: probabilidad condicional

Estado: En proceso. El alumno crea143_probabilidad_condicional.py. Refuerza conteos, denominadores, acumuladores, listas de diccionarios y None. No requiere instalación, simulación aleatoria nueva ni entrega manual.

## Explicación previa

Una tabla de contingencia cruza categorías de dos variables y cuenta observaciones en cada combinación. El total de cada fila/columna es el tamaño de un grupo.

P(A|B) se lee probabilidad deA dadoB. Se consideran solo los casos que cumplenB, y entre ellos se cuenta cuáles cumplenA. En conteos: casosA_y_B/casosB. En probabilidades: P(AyB)/P(B), conP(B)>0. Aquí la barra es notación matemática, no operador Python de OR.

Ejemplo distinto: de20alumnos,8usan autobús,6de esos8llegan temprano. Hay10alumnos tempranos en total. P(temprano|autobús)=6/8=0.75; P(autobús|temprano)=6/10=0.6; P(autobús y temprano)=6/20=0.3. Misma coincidencia, distintos grupos de referencia. No confundir saberB con saberA.

```python
ambos = 6
usuarios_autobus = 8
tempranos = 10
print(ambos / usuarios_autobus)
print(ambos / tempranos)
```

Si la condición no tiene casos, no se puede dividir por0; devolverNone y presentarNo calculable. La proporción es adimensional, no un conteo. Esta práctica describe los envíos de una tabla finita, equivalente a elegir uniformemente uno de ellos; no pretende predecir otros periodos sin evidencia.

## Actividad

```python
tabla = [
    {"zona": "Cercana", "a_tiempo": 8, "retrasados": 2},
    {"zona": "Lejana", "a_tiempo": 3, "retrasados": 7},
]
```

Cada conteo representa envíos distintos; las dos zonas y los dos estados son categorías excluyentes y cubren todos los casos de esta tabla. Los conteos dados son válidos.

1. Calcula desde las filas los totales por zona, a_tiempo, retrasados y general, y muestra la tabla con esos totales. No escribir como valores fijos los totales que deben derivarse de los datos. Puedes usar for, acumuladores y fstrings; no necesitas pandas ni formato de tabla perfecto.
2. Escribe calcular_probabilidad(casos_favorables,casos_referencia). Devuelve la proporción oNone si casos_referencia==0. La elección del grupo de referencia determina si es general, conjunta o condicional; no imprime dentro.
3. Usa esa función para calcular y mostrar:
   - P(retrasado): entre todos, cuál se retrasó.
   - P(Lejana y retrasado): entre todos, cuál cumple ambas cosas.
   - P(retrasado|Lejana): entre los lejanos, cuál se retrasó.
   - P(Lejana|retrasado): entre los retrasados, cuál es lejano.
   Para cada resultado indica numerador, denominador, significado y valor con4decimales. Las dos primeras usan el total general; en las condicionales cambia el denominador según la condición.
4. Prueba también la función con(0,0) y muestraNo calculable, sin cambiar la tabla para conseguirlo. CompruebaNone antes del formato decimal.
5. Explica en comentarios o chat por qué invertir retrasado|Lejana por Lejana|retrasado no tiene que dar lo mismo. No se piden pruebas automáticas, gráficos, aleatoriedad ni cálculos a mano.

Desde Unidad7:

```powershell
py 143_probabilidad_condicional.py
```

## Preguntas de comprensión

1. Para P(retrasado|Lejana), ¿cuál es el grupo del denominador y por qué no usas todos los envíos?
2. ¿Por qué P(retrasado|Lejana) y P(Lejana|retrasado) pueden ser distintas aunque compartan numerador?
3. Si no hubiera ningún envío lejano, ¿P(retrasado|Lejana) sería0 oNo calculable? ¿Por qué?

Fuente: [OpenStax](https://openstax.org/books/statistics/pages/3-1-terminology), consultada4noviembre2026. Pendiente revisión antes144, regla deBayes.
