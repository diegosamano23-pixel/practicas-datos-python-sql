# Ejercicio 144: regla de Bayes y tasa base

Estado: En proceso. El alumno crea144_bayes_alertas.py. Refuerza tasas decimales, proporciones condicionales, denominadores, funciones/diccionarios y None. No se exige entrega manual ni paquetes nuevos.

## Explicación previa

Bayes relaciona la condicional buscada con su inversa: P(D|A)=P(A|D)*P(D)/P(A), siP(A)>0. D=defecto, A=alerta. P(alerta|defecto) responde entre defectuosos cuántos son alertados; P(defecto|alerta) responde entre alertados cuántos son defectuosos.

Tasa base es la proporción defectuosa antes de ver alerta. Verdadero positivo es defecto alertado; falso positivo es producto sin defecto alertado. Tasa de falsa alarma se aplica al grupo SIN defecto. Las alertas totales reúnen ambos grupos; no usar solo verdaderos positivos ni todos los productos como denominador de P(defecto|alerta).

P(A)=P(A|D)*P(D)+P(A|sinD)*P(sinD). Es la suma de contribuciones desde grupos excluyentes que cubren todos los casos.

Ejemplo distinto, referencia docente:1000correos,10%spam; filtro detecta80%spam y alerta5%legítimos.100spam/900legítimos;80alertas verdaderas/45falsas; total125; P(spam|alerta)=80/125=0.64, no0.80.

```python
spam = 1000 * 0.10
legitimos = 1000 - spam
alertas_spam = spam * 0.80
alertas_legitimos = legitimos * 0.05
print(alertas_spam / (alertas_spam + alertas_legitimos))
```

Estos son conteos esperados de un modelo idealizado. Para condiciones raras hay un grupo sin condición mucho mayor, y una tasa pequeña de falsas alarmas sobre ese grupo puede superar las verdaderas alertas. Conocer solo tasa de detección no basta para interpretar una alerta.

## Actividad

Supuestos didácticos:10000productos, detector alerta90%de defectuosos y5%de productos sin defecto. No son cifras de una empresa real ni mediciones empíricas. Tasas en decimal0.90y0.05.

1. Escribe analizar_alertas(total,tasa_defectos,tasa_deteccion,tasa_falsa_alarma). Devuelve diccionario con defectuosos, sin_defecto, verdaderos_positivos, falsos_positivos, total_alertas y prob_defecto_dada_alerta.
2. Calcula las cantidades desde las tasas: defectuosos=total*tasa_defectos y grupo sin defecto=total-defectuosos. Aplica detección al primer grupo y falsas alarmas al segundo. Usa verdaderos_positivos/total_alertas para la probabilidad condicional; si total_alertas==0, solo esa probabilidad seráNone y conserva el resto del resumen. Datos dados válidos, no se pide validación arbitraria.
3. Usa la misma función en dos escenarios: tasa_defectos0.01 y0.20, manteniendo10000productos y tasas del detector0.90/0.05. Muestra parámetros de cada escenario, todos los conteos, la fracción verdaderos_positivos/total_alertas y su proporción con4decimales y porcentaje con2decimales. Las tasas son proporciones, los conteos productos; no redondear ni truncar valores internos. Estos parámetros dan conteos enteros aunque en Python se obtengan como float.
4. Prueba también tasa_deteccion0y tasa_falsa_alarma0 con el resto como escenario inicial. Muestra resumen y probabilidadNo calculable, sin formatearNone como número.
5. Explica en comentarios o chat por qué90%de detección no implica90%de defectos entre alertados, y qué cambió entre tasa base1%y20%. No usar azar, no eliminar falsas alertas del denominador ni asumir alerta como defecto confirmado.

No se solicitan gráficos, archivos ni pruebas automáticas ni cálculo manual. Se trabaja por frecuencias naturales para entender Bayes sin memorizar solo la fórmula.

Desde Unidad7:

```powershell
py 144_bayes_alertas.py
```

## Preguntas de comprensión

1. ¿Por qué90%de detección no responde directamente a P(defecto|alerta)? ¿Qué grupo usa como denominador cada una?
2. Con pocos defectos, ¿cómo puede haber más falsas alertas que verdaderas aunque la falsa alarma sea5%?
3. ¿Qué cambia al subir tasa base de1%a20%si el detector conserva sus mismas tasas? ¿Por qué cambia la interpretación de una alerta?

Fuente: [University of Illinois](https://discovery.cs.illinois.edu/learn/Prediction-and-Probability/Bayes-Theorem/), consultada4noviembre2026. Pendiente revisión antes145, variable aleatoria y esperanza.
