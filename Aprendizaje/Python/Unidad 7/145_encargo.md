# Ejercicio 145: variable aleatoria y esperanza

Estado: En proceso. El alumno crea145_variable_esperanza.py. Refuerza ponderación, acumuladores, listas de diccionarios, funciones y simulación NumPy. No se exigen cálculos manuales ni instalación de paquetes.

## Explicación previa

Variable aleatoria asigna un número a cada resultado de un experimento. Aquí X es número de incidencias en un turno, antes de saber cuántas habrá. Una distribución discreta enumera sus valores posibles y sus probabilidades. Probabilidades entre0y1 y suma1; conservar la correspondencia valor/probabilidad.

Esperanza E(X)=suma(valor*probabilidad). Es el promedio teórico ponderado por probabilidades, no el resultado que necesariamente ocurrirá. Ejemplo distinto: dado justo tiene E(X)=(1+2+3+4+5+6)/6=3.5, aunque ninguna cara tiene3.5. Dividir entre6sirve en ese ejemplo porque todos los valores tienen probabilidad1/6; no hacerlo para distribuciones con probabilidades desiguales.

```python
valores_dado = [1, 2, 3, 4, 5, 6]
print(sum(valores_dado) / 6)  # 3.5
```

Para simular valores con probabilidades distintas, usa rng.choice(valores,size=n,p=probabilidades). Elige solo entre valores, respetando p en el mismo orden; los valores pueden repetirse. Si omites p se vuelve uniforme y cambias el modelo. Crea generador una vez antes del recorrido. La media simulada es observada y puede diferir de la esperanza teórica.

## Actividad

Modelo ficticio de incidencias por turno, con distribución fija y turnos independientes:

```python
distribucion = [
    {"valor": 0, "probabilidad": 0.10},
    {"valor": 1, "probabilidad": 0.40},
    {"valor": 2, "probabilidad": 0.30},
    {"valor": 3, "probabilidad": 0.20},
]
```

Las probabilidades proporcionadas son válidas; no se pide implementar validación genérica de cualquier tabla de entrada ni normalizar pesos incorrectos.

1. Escribe calcular_esperanza(distribucion). Usa un acumulador fuera del for para sumar valor*probabilidad; devuelve un número, sin imprimir dentro ni dividir después entre número de filas.
2. Muestra tabla de valores y probabilidades, suma de probabilidades y esperanza. Identifica E(X) como media teórica de incidencias por turno y muéstrala con4decimales. Conserva precisión interna.
3. Forma listas valores y probabilidades desde los mismos registros; puedes usar for/append. Crea rng=np.random.default_rng(123) una vez y recorre tamaños [10,10000]. Simula cada bloque con rng.choice(valores,size=n,p=probabilidades).
4. Muestra n, media observada del bloque usando np.mean y diferencia media_observada-esperanza, con4decimales y significado de incidencias por turno. Muestra también las10observaciones del primer bloque. No hace falta mostrar10000valores.
5. Explica en comentarios o chat si la esperanza pertenece a los resultados individuales posibles y por qué sigue siendo válida si no puede observarse en un solo turno. Distingue media del modelo de la de cada bloque simulado; no afirmar que cada turno tendrá la esperanza ni manipular resultados para forzar coincidencia.

Referencia docente: esperanza de esta distribución0*0.10+1*0.40+2*0.30+3*0.20=1.6incidencias por turno; es apoyo, no cálculo manual del alumno.

Desde Unidad7:

```powershell
py 145_variable_esperanza.py
```

## Preguntas de comprensión

1. ¿Por qué la esperanza puede ser1.6aunque ningún turno pueda tener1.6incidencias?
2. ¿Qué pasaría con el modelo si llamaras choice sin pasar p? ¿Usaría estas mismas probabilidades?
3. ¿Por qué la media de10turnos simulados puede diferir de la esperanza sin que el programa esté mal? ¿La esperanza garantiza el resultado de un turno?

Fuentes: [OpenStax](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation), [NumPy](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.choice.html), consultadas4noviembre2026. Pendiente revisión antes146, distribución binomial. Sin gráficos, archivos o unittest extra obligatorios.
