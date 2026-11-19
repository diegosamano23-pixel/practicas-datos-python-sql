# Ejercicio 146: distribución binomial

Estado: En proceso. El alumno crea146_distribucion_binomial.py. Refuerza variable aleatoria/esperanza, varianza, máscaras, frecuencia relativa, funciones y generador reproducible. No se exige cálculo manual ni instalación.

## Explicación previa

Una binomial cuenta éxitos en n ensayos. Sus supuestos: n fijo, cada ensayo tiene evento contado o no contado, independencia y probabilidad p constante. Éxito significa que ocurre el evento contado: puede ser defecto, aunque sea indeseable en el negocio. Independencia implica que conocer un resultado no modifica las probabilidades de los demás bajo el modelo.

Ejemplo distinto: contar caras en4lanzamientos independientes de moneda justa. n=4,p=0.5; posibles conteos0a4; esperanza=n*p=2, varianza=n*p*(1-p)=1. No significa que cada grupo tenga2caras. Probabilidad de cero caras=(1-p)**n=0.0625, porque deben ser cuatro cruces y se multiplican probabilidades de ensayos independientes.

```python
import numpy as np
rng = np.random.default_rng(7)
conteos = rng.binomial(n=4, p=0.5, size=3)
print(conteos.shape)  # (3,)
```

Cada elemento es un número de caras en un grupo de4lanzamientos. n=ensayos por grupo, size=cantidad de grupos; no confundirlos. Una causa compartida que hace que varios fallos ocurran juntos puede romper independencia, aunque cada producto tenga una probabilidad marginal de defecto.

## Actividad

Modelo didáctico: lotes de20productos. Cada producto tiene probabilidad0.10de ser defectuoso, constante e independiente de los demás. X=número de defectuosos por lote. No se afirma que esta independencia esté demostrada en una fábrica real.

1. Crea un generador np.random.default_rng(123) y simula10000lotes con rng.binomial, pasando n=20,p=0.10,size=10000. Usa nombres como productos_por_lote y cantidad_lotes para distinguir parámetros. Muestra parámetros, forma del array y primeros10conteos.
2. Escribe resumir_lotes(lotes). Devuelve diccionario con cantidad_lotes, media_observada, varianza_observada, lotes_sin_defectos y frecuencia_sin_defectos. Usa len, np.mean, np.var(...,ddof=0) y máscara lotes==0. Frecuencia=conteo de lotes sin defectos/cantidad de lotes, no dividido entre productos_por_lote. No imprime dentro. Datos válidos no vacíos; no se pide validación genérica.
3. Calcula desde los parámetros media_teorica=n*p, varianza_teorica=n*p*(1-p) y probabilidad_cero=(1-p)**n. Muestra junto a observados con4decimales, identificando media como defectuosos por lote, varianza en defectuosos² y frecuencia/probabilidad como proporciones. Conserva precisión interna.
4. Explica en comentarios o en el chat cómo se comparan resultados observados y teóricos, qué representa cada elemento del array y por qué no todos los lotes tienen que igualar la esperanza. No se exige coincidencia exacta ni tests automáticos ni gráfico.

Referencia docente: E=2defectuosos por lote, varianza1.8, P(X=0)=0.9**20≈0.1215767. No es una entrega manual del alumno ni garantía para cada lote. Son cantidades del modelo.

Desde Unidad7:

```powershell
py 146_distribucion_binomial.py
```

## Preguntas de comprensión

1. ¿Qué diferencia hay entre n=20y size=10000en esta simulación? ¿Qué cuenta cada elemento del array?
2. Si esperanza es2, ¿deben tener exactamente2defectuosos todos los lotes? ¿Por qué?
3. Si una avería de máquina provoca varios defectos juntos, ¿podemos mantener sin revisar el supuesto de independencia? ¿Por qué importa para el modelo binomial?

Fuentes: [OpenStax](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution), [NumPy](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.binomial.html), consultadas4noviembre2026. Revisión pendiente antes147, distribución normal y puntuación z.
