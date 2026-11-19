# Ejercicio 127, parte B: diseño del proyecto 4

La implementación, las pruebas y la comprensión de la parte A y su variación fueron revisadas. Esta parte diseña el proyecto; todavía no se comienza su programación. El ejercicio 127 completo se aprueba al revisar este diseño y su explicación.

## Qué significa diseñar

Diseñar es dejar por escrito quién necesita el análisis, qué quiere decidir, qué datos se requieren y cómo se comprobará el resultado. El alcance indica qué se incluye y qué queda fuera.

Una pregunta de negocio expresa qué necesita saber una persona. Una métrica define el cálculo para responder. Un criterio de aceptación es una condición comprobable que indica si la solución cumple lo acordado.

Ejemplo distinto del proyecto: una biblioteca quiere conocer cuántos préstamos se registran cada mes. La métrica puede ser el número de préstamo_id distintos dentro del mes. Un criterio de aceptación sería que cada préstamo válido del periodo se cuente una sola vez y que los conteos mensuales coincidan con el detalle del mismo periodo. Cada fila de su tabla podría representar un préstamo de un libro, definido explícitamente antes del análisis.

## Tu entrega

Crear `127_diseno_proyecto4.md` dentro de Unidad 6. Tema propuesto: análisis de ventas de una papelería con un catálogo de productos. Puedes proponer otro tema abordable con fuentes y reglas suficientes.

Redactar las secciones siguientes con tus propias decisiones. Esta guía no contiene el diseño resuelto.

### 1. Usuario, objetivo y decisión

Indicar quién consultará el reporte, qué necesita entender y qué decisión concreta podría apoyar. No basta con decir que el objetivo es practicar Python.

### 2. Preguntas y alcance

Escribir tres preguntas de negocio. Indicar periodo, límites de fechas, unidades monetarias y qué se incluye o excluye. Dejar claro si hay devoluciones, descuentos, impuestos o envío en el análisis; no prometer indicadores para los que no se proponen datos.

### 3. Fuentes propuestas

Describir las tablas o archivos necesarios y su origen. Puedes proponer datos ficticios declarados; los archivos del proyecto se prepararán después de aprobar el diseño. Si eliges datos públicos, registrar referencia, condiciones de uso y periodo cubierto, que revisaremos antes de utilizarlos.

El proyecto tendrá datos propios. Los archivos del 127 sirven como referencia de estructura, no como un proyecto terminado al que solo se cambia el nombre.

### 4. Filas, claves y unión

Definir qué representa una fila de cada tabla, sus claves, qué identificadores pueden repetirse y por qué. Proponer al menos una unión, indicando columnas relacionadas, tipo de unión y relación esperada, por ejemplo muchas a una. Explicar cómo detectarás referencias sin coincidencia y una unión que multiplique registros.

### 5. Diccionario de datos

Describir los campos propuestos de cada tabla. Usar una tabla Markdown con estas columnas:

| Tabla | Campo | Tipo propuesto | Significado | Unidades | ¿Permite ausentes? | Regla de validación |
| --- | --- | --- | --- | --- | --- | --- |

No es necesario crear aún los CSV. Para una fecha o identificador, la unidad puede ser no aplica; para una cantidad o importe, especificar la unidad correspondiente.

### 6. Métricas y criterios de aceptación

Definir al menos tres métricas, indicando su cálculo, qué filas participan y su nivel de agrupación. Añadir criterios comprobables: no solo decir que el resultado debe estar bien. Considerar controles de identidades, duplicados y conciliación cuando correspondan al modelo elegido.

### 7. Calidad y preparación

Explicar qué hacer ante fechas imposibles, datos ausentes, números no válidos, claves desconocidas y duplicados. Definir qué se acepta, qué queda pendiente o excluido y qué evidencia permitiría corregirlo. Conservar fuentes y motivos; distinguir fuera de alcance de dato inválido.

### 8. Análisis y gráficos

Proponer dos agregaciones, incluyendo análisis por periodo. Elegir tres gráficos y explicar qué pregunta responde cada uno, sus ejes, unidades y datos utilizados. Elegir el gráfico según la pregunta; no exigir tres tipos diferentes si no aportan claridad.

### 9. Entregables, pruebas y ejecución

Proponer archivos de detalle, exclusiones, resúmenes, gráficos, informe y README, según lo que necesite el caso. Describir pruebas de reglas importantes y cómo otra persona podrá reproducir el resultado con las fuentes, dependencias y comandos indicados. Los resultados futuros deberán permitir un resumen con tres hallazgos, límites y dos recomendaciones sustentadas; todavía no inventar esos hallazgos.

## Cómo se revisará

Las preguntas deben poder responderse con los campos propuestos. Las métricas y los gráficos deben corresponder a la granularidad y a las preguntas. Las reglas y los criterios deben permitir comprobar el resultado. El alcance debe poder implementarse con las herramientas ya estudiadas.

Después de revisar el documento se harán preguntas sobre las decisiones tomadas. Cuando esté aprobado, se cerrará el ejercicio 127 y se prepararán los datos y las fases de implementación del proyecto 4. La unidad 6 y la actualización del CV se cierran después del proyecto, no solo del diseño.
