# Práctica 187: Arquitectura ETL vs ELT para Pedidos

## 1. Ruta ETL (Extraer, Transformar, Cargar)
En el enfoque ETL, la transformación y validación de los datos ocurren
**antes** de cargarlos en la base de datos relacional (PostgreSQL).
Python actúa como el motor de procesamiento.

```mermaid
graph TD
    A[API / JSON Anidado] -->|Extraer| B[Script Python: aplanar_pedidos]
    B -->|Validar y Filtrar| C{¿Es válido?}
    C -->|No: ErrorValidacion| D[Tabla / Registro de Rechazados con Motivo]
    C -->|Sí: Fila Válida| E[Cargar a PostgreSQL: Tabla de Pedidos Válidos]
```

## 2. Ruta ELT (Extraer, Cargar, Transformar)
```mermaid
graph TD
    A[API / JSON Anidado] -->|Extraer y Cargar Directo| B[PostgreSQL: Tabla de JSON Bruto]
    B -->|Transformar y Validar con SQL| C{¿Cumple reglas?}
    C -->|No| D[Tabla / Vista de Rechazados / Auditoría]
    C -->|Sí| E[Tabla de Pedidos Válidos y Limpios]
```

### Respuestas a las preguntas finales:

1. **¿Dónde se detectaría `cantidad = "2"` en cada ruta?**
   * **En la ruta ETL:** Se detectaría de forma inmediata **en Python** (específicamente al ejecutar la función `validar_fila()`), lanzando un error de tipo (`TIPO_INVALIDO`) y aislando el registro en la lista de rechazados *antes* de intentar conectarse a la base de datos.
   * **En la ruta ELT:** El dato incorrecto se cargaría primero de forma cruda a la base de datos. Se detectaría posteriormente **en PostgreSQL** al momento de ejecutar la consulta de transformación o validación SQL (por ejemplo, al aplicar un `CAST` o verificar tipos con restricciones/funciones), moviendo el registro a una tabla de auditoría de errores tras la carga masiva.

2. **¿Desde qué datos repetirías la transformación si el JSON bruto ya está guardado en PostgreSQL y cambia una regla?**
   * Si el JSON bruto ya está almacenado en la base de datos y una regla de negocio cambia (por ejemplo, la forma de limpiar un campo o un nuevo criterio de validación), **repetirías el proceso extrayendo nuevamente los datos directamente desde la tabla de JSON bruto** (`Extract` desde la tabla cruda interna).
   * Volverías a aplicar el pipeline de transformación (ya sea ejecutando nuevamente el script de Python actualizado sobre esos datos crudos, o relanzando las consultas SQL modificadas) para generar la nueva versión limpia de la tabla de envíos válidos sin perder la trazabilidad de la fuente original.

3. Elección de ruta

Decisión: Hoy elegiría la ruta ETL. Dado que ya contamos con toda la lógica de validación, aplanamiento, manejo de excepciones (ErrorValidacion) y adaptación de esquemas implementada y probada en Python, nos ahorra complejidad en la base de datos.

Qué se requeriría para usar la otra ruta (ELT): Si quisiéramos migrar a ELT, tendríamos que reescribir toda esa lógica algorítmica y de excepciones en funciones complejas de PL/pgSQL o procedimientos almacenados dentro de PostgreSQL, además de configurar tablas de auditoría y parsing de JSON avanzado.

Precisión de validación en ELT: Un CAST por sí solo podría convertir implícitamente un texto como "2" en el entero 2, aceptando un dato erróneo que nuestras reglas de negocio deberían rechazar. Para evitarlo y verificar estrictamente el tipo original antes de convertir, debemos evaluar el tipo nativo del JSON con funciones como jsonb_typeof(detalle->'cantidad'), donde "2" devuelve explícitamente 'string' y 2 devuelve 'number', permitiéndonos aislar el rechazo correctamente.
