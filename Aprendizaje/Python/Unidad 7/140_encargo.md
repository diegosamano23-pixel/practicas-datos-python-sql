# Ejercicio 140: población, muestra y unidad de análisis

Estado: En proceso. El alumno crea140_poblacion_muestra.py. Refuerza listas de diccionarios, identificadores, funciones y medias, con distinción entre número de filas y entidades distintas. No se exigen cálculos a mano ni paquetes nuevos.

## Explicación previa

Población objetivo es el conjunto completo de casos sobre el que queremos responder una pregunta, con alcance definido. Muestra es un subconjunto. Unidad de análisis es la entidad sobre la que se construye el resultado: para tiempo medio por envío, un envío; para nota final por alumno, un alumno. La misma entidad puede aparecer en varias filas si el nivel de detalle es distinto.

Ejemplo distinto: población20alumnos de un grupo, muestra5alumnos, unidad alumno. No contar cada examen como un alumno distinto ni extender automáticamente resultados a toda la escuela. Tener todos los registros disponibles no equivale a tener todos los casos de cualquier población que se nos ocurra.

En este ejercicio cada fila será un envío distinto; un cliente puede tener varios envíos. Repetir cliente no convierte las filas en duplicados. Para contar clientes distintos puede usarse set, un conjunto de valores únicos:

```python
clientes = ["X", "X", "Y"]
print(len(clientes))  # 3 observaciones
print(len(set(clientes)))  # 2 clientes distintos
```

Puedes formar primero la lista de clientes con un for y append, y después aplicar len(set(lista_clientes)); no hace falta sintaxis de comprensión de listas. El conjunto no tiene un orden significativo, pero aquí solo contamos sus elementos.

## Actividad

Para este ejemplo suponemos que la lista contiene TODOS los envíos de un turno específico. Esa es nuestra población objetivo; no los de toda la empresa en cualquier fecha. Cada número es tiempo en minutos.

```python
envios = [
    {"envio_id": 1, "cliente_id": "A", "tiempo": 10},
    {"envio_id": 2, "cliente_id": "A", "tiempo": 12},
    {"envio_id": 3, "cliente_id": "A", "tiempo": 14},
    {"envio_id": 4, "cliente_id": "B", "tiempo": 30},
    {"envio_id": 5, "cliente_id": "C", "tiempo": 18},
    {"envio_id": 6, "cliente_id": "C", "tiempo": 22},
]
```

1. Escribe resumir_envios(registros). Devuelve diccionario con cantidad_envios, clientes_distintos y media_tiempo. Usa len, conjunto de clientes y statistics.mean sobre los tiempos. Entradas válidas no vacías; no se exige validar cualquier lista arbitraria. No imprime dentro.
2. Crea muestra_1=envios[:3] y muestra_2=envios[3:]. Las dos se seleccionan por posición, no aleatoriamente. Conserva envios completo y no elimines filas por repetir cliente.
3. Muestra resumen de población, muestra1 y muestra2: identifica cada caso, cantidad de envíos, clientes distintos y media en minutos con dos decimales. Muestra también los envio_id incluidos en cada grupo, para saber qué observaciones estás comparando. Puedes usar for y listas auxiliares sin funciones adicionales obligatorias.
4. Explica por escrito en comentarios o en el chat cuál es la población objetivo, cuál es la unidad de análisis y por qué muestras de igual tamaño pueden producir medias diferentes. Reconoce que observar parte de un turno no permite afirmar por sí solo el promedio de otros turnos o del mes completo.

Referencia docente: población suma106min/6envíos=17.6667min; muestra1 suma36/3=12min; muestra2 suma70/3=23.3333min. Son resultados de referencia para comprobar el programa, no entrega manual del alumno. Las muestras tienen mismo número de envíos, pero no los mismos clientes ni tiempos.

Desde Unidad7:

```powershell
py 140_poblacion_muestra.py
```

## Preguntas de comprensión

1. Para el tiempo medio por envío, ¿la unidad de análisis es envío o cliente? ¿Por qué no debes eliminar filas solo porque se repite cliente_id?
2. ¿Por qué ambas muestras pueden tener igual número de envíos y medias distintas sin que sea un error del código?
3. Si estos datos cubren un turno, ¿basta su media para afirmar cuál será la media de todo el mes? ¿Qué alcance sí puedes describir directamente?

No se solicitan gráficos, pruebas automáticas nuevas ni selección aleatoria. Próximo ejercicio141profundiza sesgos de selección y medición. Estado pendiente de revisión, sin afirmar representatividad por tener un subconjunto.
