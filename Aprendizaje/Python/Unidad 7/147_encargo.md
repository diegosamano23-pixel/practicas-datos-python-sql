# Ejercicio 147: distribución normal y estandarización

Estado: En proceso. El alumno crea147_normal_estandarizacion.py. Refuerza media/desviación, condiciones, funciones, máscaras y simulación. Sin cálculos manuales obligatorios ni paquetes nuevos.

## Explicación previa

La normal es una distribución continua y simétrica con forma de campana. Se describe por media mu y desviación sigma positiva, no por sigma como varianza. No asumir que cualquier dato con media y desviación conocidas sea normal; aquí se elige ese modelo para simular.

Puntuación z=(x-mu)/sigma mide distancia a la media en desviaciones estándar, con signo. Es adimensional, no porcentaje ni probabilidad. Ejemplo distinto: puntuación90,media70,desviación10 daz2, dosdesviaciones por encima. Una puntuación50 daz-2. Si sigma0, devolverNone porque z no se puede calcular.

```python
puntuacion = 90
media = 70
desviacion = 10
print((puntuacion - media) / desviacion)  # 2.0
```

Estandarizar resta centro y divide por escala positiva. Esto conserva la forma de la distribución: no convierte cualquier dato en una campana. Si los datos proceden de una normal y se usan sus parámetros teóricos, el modelo transformado es normal estándar, media0/desviación1. La media/desviación de una muestra serán aproximadas, no exactas por obligación.

En una normal, proporciones de referencia dentro de1y2desviaciones son≈0.6827y0.9545. np.abs(z)<=1 y<=2 cuentan ambos lados: abs quita el signo, y al sumar máscara se cuentan ocurrencias. Esto no es una regla universal para cualquier dato estandarizado.

rng.normal(loc=media,scale=desviacion,size=n) genera nvalores normales. scale es desviación, no varianza. np.std(array,ddof=0) obtiene desviación descriptiva del conjunto observado, análogo a pstdev.

## Actividad

Modelo ficticio de temperaturas con media20°C y desviación2°C; no corresponde a mediciones reales ni calibración comprobada de un equipo.

1. Crea rng=np.random.default_rng(123) y simula10000temperaturas con normal(loc=20,scale=2,size=10000). Muestra parámetros y primeros10valores, media observada np.mean y desviación observada np.std(ddof=0), identificando°C.
2. Escribe calcular_z(valores,media,desviacion). Devuelve (valores-media)/desviacion oNone si desviacion==0. Valores será número o array NumPy según llamada, datos válidos salvo caso cero que se pide; no validar otras entradas arbitrarias.
3. Aplica función a np.array([16,20,24]) con media20/desviación2 y muestra temperatura/z de cada una. No etiquetar z con°C ni como porcentaje. Prueba también un valor con desviación0 y presentaNo calculable sin formatearNone.
4. Estandariza todas las temperaturas simuladas mediante la misma función con media20/desviación2 DEL MODELO, no medias estimadas de la muestra. Muestra media y desviación de z, que deben rondar0y1 sin forzar igualdad.
5. Calcula frecuencia observada de np.abs(z)<=1 y de np.abs(z)<=2; cuenta True y divide por total de temperaturas. Presenta frecuencias con4decimales junto a referencias teóricas0.6827/0.9545 y explica si son exactas o aproximadas. Interpreta los intervalos también como18a22°C y16a24°C. No necesitas calcular integral/CDF ni instalarSciPy.

Resultados y explicación con4decimales, unidades en temperaturas/resúmenes originales y z/proporciones sin unidades. No se exigen gráficos, archivos ni unittest. La interpretación puede quedar en comentarios o en chat.

Desde Unidad7:

```powershell
py 147_normal_estandarizacion.py
```

## Preguntas de comprensión

1. ¿Qué significa z=-2 y qué unidad tiene? ¿Es una probabilidad negativa?
2. En normal(loc=20,scale=2), ¿scale representa varianza o desviación estándar?
3. ¿Estandarizar cualquier conjunto garantiza que tendrá distribución normal? ¿Qué modifica y qué no modifica esta transformación?

Fuentes: [OpenStax](https://openstax.org/books/introductory-statistics-2e/pages/6-1-the-standard-normal-distribution), [NumPy](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.normal.html), consultadas4noviembre2026. Revisar antes148, ley de grandes números.
