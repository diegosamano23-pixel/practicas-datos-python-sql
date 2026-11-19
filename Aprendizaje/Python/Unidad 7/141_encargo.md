# Ejercicio 141: sesgo de selección y medición

Estado: En proceso. El alumno crea141_sesgos_datos.py. Refuerza población/muestra, filtros, listas de diccionarios, función con nombre de campo y comparación de medias. No se exigen cálculos manuales ni paquetes nuevos.

## Explicación previa

Sesgo es una desviación sistemática asociada al modo de seleccionar, medir o analizar. No diagnosticar sesgo solo porque dos medias son distintas: también puede haber variación entre muestras. Aquí conocemos mecanismos concretos en una simulación.

Selección: excluir casos relevantes de la población objetivo. Ejemplo distinto: preguntar satisfacción de todos los compradores solo en canal web, sin compradores exclusivos de tienda. Más respuestas del mismo canal no resuelven automáticamente la exclusión.

Medición: un instrumento o procedimiento desplaza sistemáticamente las medidas. Ejemplo distinto: regla que suma1cm en cada lectura. Más cajas medidas con esa regla siguen desplazadas; no es un problema que se arregle solo con más datos.

```python
import statistics
referencia_cm = [10, 20, 30]
registrado_cm = [11, 21, 31]
print(statistics.mean(registrado_cm) - statistics.mean(referencia_cm))  # +1 cm
```

Para distinguir efectos, primero compara grupos usando la misma medición y luego mediciones usando los mismos casos. Una diferencia negativa de tiempo medido no implica que los envíos hayan sido realmente más rápidos.

## Actividad

Población objetivo: los seis envíos de este turno. Para enseñar el problema se proporciona tiempo de referencia verificado. El sistema registrado omite2min iniciales de todos los envíos. En datos reales no se supone esa referencia sin evidencia.

Aclaración del escenario: ambos campos son ficticios para practicar, pero referencia representa la duración correcta y registrado lo guardado por un cronómetro que empieza2min tarde. Un envío que realmente dura10min queda registrado como8min; uno de30min, como28min. El envío no se hizo más rápido: faltan2min en la medición. Incluso midiendo todos los casos con ese sistema se conserva el desfase. Aquí conocemos el mecanismo por diseño de la simulación.

```python
envios = [
    {"id": 1, "zona": "Cercana", "referencia": 10, "registrado": 8},
    {"id": 2, "zona": "Cercana", "referencia": 12, "registrado": 10},
    {"id": 3, "zona": "Cercana", "referencia": 14, "registrado": 12},
    {"id": 4, "zona": "Lejana", "referencia": 30, "registrado": 28},
    {"id": 5, "zona": "Lejana", "referencia": 18, "registrado": 16},
    {"id": 6, "zona": "Lejana", "referencia": 22, "registrado": 20},
]
```

Todos los tiempos están en minutos. Entradas válidas, listas no vacías.

1. Escribe resumir_mediciones(registros,campo). Devuelve diccionario con n y media. campo es el nombre de la clave que se leerá (referencia o registrado). Dentro del recorrido, registro[campo] selecciona dinámicamente esa medida. No imprimir dentro.
2. Crea una lista solo de zona Cercana sin modificar envios; conserva todos los datos originales.
3. Usa la misma función para mostrar cuatro escenarios: todos/referencia, cercanos/referencia, todos/registrado y cercanos/registrado. Identifica claramente casos y campo; muestra IDs incluidos, n, media en minutos con2decimales y diferencia frente a media de todos/referencia. Diferencia=media_escenario-media_referencia_total. No utilizar valor absoluto, para conservar dirección.
4. Para comparar selección, contrasta todos/referencia con cercanos/referencia. Para comparar medición, contrasta todos/referencia con todos/registrado. Explica esas dos causas y qué ocurre en cercanos/registrado, en comentarios o chat. No decir que menor media registrada significa mejora real. No sobrescribir campos ni ajustar datos a mano ni excluir lejanos de la fuente.

Referencia docente: media de todos/referencia106/6≈17.6667min; cercanos/referencia12min; todos/registrado94/6≈15.6667min; cercanos/registrado10min. Diferencias respecto al primer escenario0,≈-5.6667,-2y≈-7.6667. Se ofrecen para comprobación, no se exige entrega manual del alumno.

Desde Unidad7:

```powershell
py 141_sesgos_datos.py
```

## Preguntas de comprensión

1. ¿Por qué recoger más envíos cercanos no garantiza representar todos los envíos del turno?
2. Si registramos todos los envíos con el sistema que omite2min, ¿se elimina el sesgo de medición por tener más datos?
3. Para estudiar selección sin mezclarla con medición, ¿qué dos escenarios debes comparar? ¿Qué mantienes igual?

Fuente: [Statistics Canada](https://www150.statcan.gc.ca/n1/edu/power-pouvoir/ch6/nse-endae/5214806-eng.htm), consultada4noviembre2026. Sin tests/gráficos ni selección aleatoria obligatorios; revisión pendiente antes142.
