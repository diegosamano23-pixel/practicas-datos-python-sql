# Ejercicio 226. Diagnóstico de consulta

## La idea (una sola)

En el 223 no pudiste afirmar si la vista o la tabla era más rápida: con 4 filas, el tiempo de pgAdmin era casi todo conexión y pantalla. Para diagnosticar de verdad hace falta una **práctica controlada**:

- **Suficientes datos** para que la diferencia se note. Aquí crearás 200 000 filas.
- **Un solo cambio** entre el «antes» y el «después». Aquí, un índice.
- **La medición del servidor**, no la de pgAdmin: `EXPLAIN ANALYZE`, que ya viste en el ejercicio 75.
- **Repetir** cada medición varias veces.

`EXPLAIN ANALYZE` ejecuta la consulta y muestra **cómo** la resolvió PostgreSQL (el plan) y **cuánto tardó** (`Execution Time`, en milisegundos).

**Por qué se usa en equipos reales:** «la consulta está lenta» no se arregla creando índices al azar. Primero se lee el plan, se identifica el paso costoso, se cambia una sola cosa y se mide otra vez.

## Sintaxis (repaso del 74 y el 75, con dos piezas nuevas)

```sql
EXPLAIN ANALYZE
SELECT ... FROM tabla WHERE columna = valor;
```

Qué leer en el resultado:

| Línea | Qué significa |
| --- | --- |
| `Seq Scan on tabla` | Leyó **toda** la tabla, fila por fila |
| `Index Scan` o `Bitmap Index Scan` / `Bitmap Heap Scan` | Usó un índice para ir directo a las filas |
| `rows=400` (dentro de `actual`) | Filas que realmente devolvió ese paso |
| `Rows Removed by Filter: N` | Filas que leyó y **descartó** por no cumplir el `WHERE` |
| `Execution Time: X ms` | Lo que tardó el servidor en ejecutar |

Dos piezas nuevas:

- **`ANALYZE tabla;`** (sin `EXPLAIN`) actualiza las **estadísticas**: lo que PostgreSQL sabe de cuántas filas hay y cómo se reparten. Con ellas elige el plan. Las tablas `TEMP` no las actualiza solo, así que hay que correrlo después de cargar datos o de crear un índice.
- **`pg_size_pretty(pg_relation_size('nombre'))`** muestra cuánto espacio ocupa una tabla o un índice.

## Ejemplo ejecutable

Visitas a un gimnasio, con 50 000 filas generadas. Ejecútalo en una pestaña nueva de pgAdmin, **en una sola pestaña** porque son tablas temporales:

```sql
CREATE TEMP TABLE visitas_diag_demo AS
SELECT i AS visita_id,
       i % 1000 AS socio_id,
       (i % 90) + 10 AS minutos
FROM generate_series(1, 50000) AS g(i);

ANALYZE visitas_diag_demo;

-- Antes: sin índice
EXPLAIN ANALYZE
SELECT * FROM visitas_diag_demo WHERE socio_id = 42;
```

Verás `Seq Scan on visitas_diag_demo`, `actual ... rows=50` y `Rows Removed by Filter: 49950`: leyó 50 000 filas para quedarse con 50.

```sql
CREATE INDEX idx_visitas_diag_socio ON visitas_diag_demo (socio_id);
ANALYZE visitas_diag_demo;

-- Después: con índice
EXPLAIN ANALYZE
SELECT * FROM visitas_diag_demo WHERE socio_id = 42;
```

Ahora el plan usa el índice (`Bitmap Index Scan` o `Index Scan`) y ya no aparece `Rows Removed by Filter` en la lectura de la tabla. Los milisegundos exactos cambian en cada computadora; lo que se compara es el **mismo** `Execution Time` antes y después.

## Tu práctica (3 pasos)

**Archivos de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Consultas de pgAdmin | `Unidad 9/` | `226_consultas_pgadmin.sql` |
| Mediciones y conclusión | `Unidad 9/` | `226_diagnostico.md` |

Puedes usar cualquier base, porque la tabla es temporal. Ejecuta **todo en la misma pestaña** del Query Tool. En este ejercicio no se usa dbt.

**Paso 1. Prepara los datos.** Copia esto en tu archivo y ejecútalo:

```sql
CREATE TEMP TABLE ventas_226 AS
SELECT i AS fila_id,
       'P' || (i % 500) AS producto_id,
       DATE '2026-01-01' + (i % 365) AS fecha,
       ((i % 100) + 0.5)::NUMERIC(10, 2) AS importe
FROM generate_series(1, 200000) AS g(i);

ANALYZE ventas_226;
```

Comprueba con un `COUNT(*)` que tiene **200 000** filas, y con otro `COUNT(*)` que `producto_id = 'P7'` tiene **400**.

**Paso 2. Diagnóstico sin índice.** Ejecuta **tres veces** el `EXPLAIN ANALYZE` de esta consulta:

```sql
SELECT fila_id, fecha, importe
FROM ventas_226
WHERE producto_id = 'P7';
```

En `226_diagnostico.md`, anota: el tipo de recorrido (`Seq Scan`…), las filas devueltas, `Rows Removed by Filter` y los tres `Execution Time`.

**Paso 3. Un solo cambio y medir otra vez.**

1. Crea un índice llamado `idx_ventas_226_producto` sobre `producto_id` y ejecuta `ANALYZE ventas_226;`.
2. Repite **tres veces** el mismo `EXPLAIN ANALYZE`. Anota el tipo de recorrido y los tres `Execution Time`.
3. Anota cuánto ocupa el índice, con `pg_size_pretty(pg_relation_size('idx_ventas_226_producto'))`.
4. Escribe una conclusión de 3 a 5 líneas: qué cambió en el plan, cuánto cambió el tiempo (compara los promedios) y qué cuesta el índice.

## Preguntas de comprensión

1. En el plan sin índice, ¿qué significa `Rows Removed by Filter` y por qué es una señal de trabajo desperdiciado?
2. ¿Por qué en este ejercicio sí puedes comparar tiempos y en el 223 no?
3. El índice no es gratis. ¿Qué cuesta y en qué caso no convendría crearlo?

**Lo que repasas:** índices (74), `EXPLAIN` y `EXPLAIN ANALYZE` (75), `generate_series` (209), medición repetida (223) y `COUNT(*)` con `WHERE`.
