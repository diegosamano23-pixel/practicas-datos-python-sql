# Ejercicio 205. Granularidad de una tabla de hechos

## Qué problema resuelve

Antes de sumar o unir una tabla, hay que saber **qué representa cada fila**. A eso se le llama **granularidad** (en inglés, *grain*).

- **Ejemplo aplicado:** en una tabla de ventas, una fila puede ser un ticket completo o un producto dentro del ticket. Si alguien cree que cada fila es un ticket y cuenta filas para saber cuántos tickets hubo, el resultado sale inflado.
- **Por qué se usa en equipos reales:** la granularidad se escribe al diseñar la tabla. Así todos saben qué se puede sumar, qué clave identifica cada fila y cómo comprobar que no hay filas repetidas.

Una forma práctica de declararla es una frase de la forma «una fila representa ___, identificada por ___».

## Sintaxis nueva

**Clave primaria compuesta.** Cuando una sola columna no basta para identificar la fila, la clave se forma con varias columnas. Se declara al final de la tabla:

```sql
PRIMARY KEY (columna_1, columna_2)
```

La combinación de valores no puede repetirse, aunque cada columna por separado sí repita valores.

**Comprobar la granularidad con datos.** Agrupa por las columnas de la clave declarada y busca grupos con más de una fila. Si la consulta no devuelve nada, la clave sí identifica cada fila:

```sql
SELECT columna_1, columna_2, COUNT(*) AS filas
FROM tabla
GROUP BY columna_1, columna_2
HAVING COUNT(*) > 1;
```

Esto reutiliza `GROUP BY` con `HAVING` del ejercicio 59.

## Ejemplo ejecutable

Abre una pestaña nueva de Query Tool en `practica_datos` y ejecuta el bloque completo. Usa otros datos: la asistencia a clases.

```sql
-- Una fila representa la asistencia de un alumno a una clase en una fecha,
-- identificada por (alumno_id, clase_id, fecha).
CREATE TEMP TABLE asistencia_demo (
    alumno_id INTEGER NOT NULL,
    clase_id INTEGER NOT NULL,
    fecha DATE NOT NULL,
    presente BOOLEAN NOT NULL,
    PRIMARY KEY (alumno_id, clase_id, fecha)
);

INSERT INTO asistencia_demo (alumno_id, clase_id, fecha, presente)
VALUES
    (1, 10, '2026-11-17', TRUE),
    (1, 10, '2026-11-18', FALSE),
    (2, 10, '2026-11-17', TRUE);

-- alumno_id solo NO identifica la fila: el alumno 1 aparece dos veces
SELECT alumno_id, COUNT(*) AS filas
FROM asistencia_demo
GROUP BY alumno_id
HAVING COUNT(*) > 1;

-- La clave declarada sí la identifica: esta consulta no devuelve filas
SELECT alumno_id, clase_id, fecha, COUNT(*) AS filas
FROM asistencia_demo
GROUP BY alumno_id, clase_id, fecha
HAVING COUNT(*) > 1;
```

- **Primera consulta:** devuelve `1 | 2`, porque el alumno 1 tiene dos filas.
- **Segunda consulta:** no devuelve filas.

Después prueba a insertar otra vez `(1, 10, '2026-11-17', TRUE)`. PostgreSQL la rechaza con un error de clave duplicada (`duplicate key value violates unique constraint`).

## Tu práctica

Guarda el script como `205_granularidad.sql` en la carpeta `Unidad 9`. Ejecuta todo en una misma pestaña de Query Tool.

Datos: líneas de pedidos de una papelería. La última fila es una **captura repetida** de una línea que ya existe.

| pedido_id | linea | producto | cantidad | precio |
| ---: | ---: | --- | ---: | ---: |
| 101 | 1 | Cuaderno | 2 | 35.00 |
| 101 | 2 | Pluma | 3 | 12.00 |
| 102 | 1 | Mochila | 1 | 450.00 |
| 103 | 1 | Pluma | 10 | 12.00 |
| 103 | 2 | Cuaderno | 1 | 35.00 |
| 103 | 3 | Regla | 2 | 18.00 |
| 103 | 2 | Cuaderno | 1 | 35.00 |

### Paso 1. Declara la granularidad

Al inicio del script, escribe en un comentario SQL (`--`) la frase «una fila representa ___, identificada por ___» para esta tabla.

### Paso 2. Carga los datos tal como llegaron

Crea una tabla temporal `lineas_crudas_205` con las cinco columnas, **sin clave primaria**: `cantidad` entera y `precio` como `NUMERIC(10, 2)`. Inserta las siete filas, incluida la repetida.

### Paso 3. Comprueba la granularidad con consultas

1. Demuestra que `pedido_id` solo no identifica la fila: agrupa por `pedido_id` y muestra los pedidos con más de una fila.
2. Agrupa por la clave que declaraste y muestra los grupos con más de una fila. Debe aparecer solo la línea repetida.

### Paso 4. Crea la tabla con la clave correcta

Crea `lineas_205` con las mismas columnas y una **clave primaria compuesta** con la clave que declaraste. Inserta solo las seis filas válidas.

Después intenta insertar otra vez la fila repetida, en una instrucción aparte. Anota qué mensaje te da PostgreSQL. Para seguir trabajando después del error, ejecuta las consultas siguientes por separado.

### Paso 5. Mide el efecto en un total

Calcula el importe total por pedido (`SUM(cantidad * precio)`, agrupado por `pedido_id`), primero en `lineas_crudas_205` y luego en `lineas_205`. Para comprobar tu resultado, en `lineas_205` debes obtener:

| pedido_id | importe_total |
| ---: | ---: |
| 101 | 106.00 |
| 102 | 450.00 |
| 103 | 191.00 |

Compara el pedido 103 en ambas tablas.

## Preguntas de comprensión

1. ¿Qué representa una fila de esta tabla y por qué `pedido_id` por sí solo no la identifica?
2. ¿Qué hizo la clave primaria compuesta cuando intentaste insertar la línea repetida? ¿Qué habría pasado sin ella?
3. ¿Cuánto se infló el total del pedido 103 por la captura repetida y por qué?
4. El resultado del paso 5 tiene una fila por pedido. ¿Cuál es la granularidad de ese resultado y en qué se diferencia de la tabla original?

**Lo que repasas:**
- `CREATE TEMP TABLE`, `NOT NULL` y `PRIMARY KEY` (ejercicios 42–45 y 204).
- `GROUP BY` con `HAVING` (ejercicio 59).
- Totales por pedido (ejercicios 56 y 58).
- Duplicados exactos frente a identidad de la fila (ejercicio 91 y Proyecto 4).
