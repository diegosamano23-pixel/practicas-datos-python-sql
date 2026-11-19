# Ejercicio 142: probabilidad y frecuencia

Estado: En proceso. El alumno crea142_probabilidad_frecuencia.py. Refuerza denominadores, máscaras NumPy, funciones con diccionario, generador y semilla de unidad6. No se exige cálculo a mano ni paquetes nuevos.

## Explicación previa

Un experimento aleatorio tiene un resultado desconocido antes de realizarse. Evento es una condición o conjunto de resultados, como obtener número par. Probabilidad teórica pertenece al modelo. Con resultados igualmente probables, P(evento)=favorables/posibles. No suponer equiprobabilidad en cualquier dato real.

Ejemplo distinto: bolsa con3bolas rojas y2azules, todas igualmente posibles. P(roja)=3/5=0.6. Si en20extracciones con devolución observamos11rojas, frecuencia absoluta=11 y relativa=11/20=0.55. La frecuencia observada puede diferir de la probabilidad teórica sin error de cálculo. La devolución mantiene la composición de la bolsa.

Podemos contar ocurrencias con una máscara booleana: True suma1, False0.

```python
import numpy as np
valores = np.array([2, 3, 4, 5])
mascara = valores > 3
print(mascara.sum())  # 2
print(mascara.sum() / len(mascara))  # 0.5
```

Para el dado justo simulado, rng.integers(1,7,size=n) produce enteros1a6, porque el extremo7se excluye. np.random.default_rng(123) crea generador reproducible en este entorno. Crear una sola vez fuera del recorrido; consumirlo para cada bloque. La semilla no es el primer resultado ni obliga a que frecuencias coincidan con teoría. Los bloques se generan sucesivamente: no se exige que el de300sea extensión del de30.

## Actividad

Modelo: dado justo de seis caras, lanzamientos independientes. Eventos:
- Obtener5o6: probabilidad teórica2/6.
- Obtener par(2,4,6): probabilidad teórica3/6.

1. Crea rng=np.random.default_rng(123) una vez. Recorre tamaños [30,300,30000] y genera un array de tiradas por tamaño con rng.integers(1,7,size=n).
2. Para cada array forma máscara de tiradas>=5 y máscara de pares usando tiradas%2==0. Usa las mismas tiradas para ambos eventos.
3. Escribe resumir_evento(mascara). Recibe máscara booleana no vacía y devuelve diccionario total, ocurrencias y frecuencia_relativa. total=len(mascara), ocurrencias suma de True, frecuencia ocurrencias/total. No imprimir dentro. Todas las entradas dadas son válidas, no se pide validar cualquier array vacío o mal formado.
4. Muestra por cada tamaño y evento n, ocurrencias, probabilidad teórica, frecuencia relativa y diferencia firmada frecuencia-probabilidad. Probabilidades/frecuencias/diferencias con cuatro decimales, conteos enteros. Muestra también las30tiradas del primer bloque para revisar resultados. No hace falta imprimir30mil valores.
5. Explica en comentario o chat si las frecuencias coinciden exactamente con teoría y si cada aumento de n acercó necesariamente el resultado. No manipular semilla/datos para forzar coincidencia. No afirmar que un resultado pendiente de salir esté obligado a compensar los anteriores.

Probabilidades y frecuencias son proporciones sin unidad; no etiquetarlas como número de tiradas. Más ensayos tienden a estabilizar frecuencias bajo este modelo, pero no garantizan mejora monótona ni coincidencia exacta. No se exige hacer demostración teórica, gráficos, archivos ni pruebas automáticas.

Desde Unidad7:

```powershell
py 142_probabilidad_frecuencia.py
```

## Preguntas de comprensión

1. ¿Qué diferencia hay entre probabilidad teórica y frecuencia relativa observada? ¿Qué denominador utiliza la frecuencia?
2. ¿Por qué usamos7como extremo superior en integers si el dado tiene caras1a6?
3. ¿Las300tiradas tienen que acercarse más a la teoría que las30en cada evento? ¿Una diferencia demuestra por sí sola que el generador está mal?

Fuentes: [NumPy integers](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.integers.html), [generador](https://numpy.org/doc/stable/reference/random/generator.html), verificadas4noviembre2026. Pendiente revisión antes143, probabilidad condicional.
