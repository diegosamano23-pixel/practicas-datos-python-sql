# Ejercicio 224. Modelo incremental

## La idea (una sola)

En el 223, la tabla se **reconstruía completa** en cada `dbt run`: borraba todo y volvía a calcular las 4 filas. Con millones de filas, eso tarda. Un modelo **incremental** construye la tabla completa solo la primera vez; después **procesa únicamente un lote**: las filas nuevas o recientes.

Para eso necesita dos cosas:

1. **Qué lote tomar:** un filtro. Aquí: las filas con fecha mayor o igual que la última fecha que ya está en la tabla. Volver a leer el último día permite recoger correcciones recientes; se llama **ventana de reproceso** (ya la viste en el 192).
2. **Qué hacer si una fila del lote ya existe:** con una **clave única** (`unique_key`), dbt borra la versión vieja de esa clave e inserta la nueva. Es la misma idea del *upsert* (191): no se duplica nada.

**Por qué se usa en equipos reales:** las tablas de hechos crecen todos los días. Procesar solo lo nuevo ahorra tiempo, pero hay que **comprobar** que el resultado sea igual a una reconstrucción completa.

## Sintaxis nueva

```sql
{{ config(
    materialized='incremental',
    unique_key='prestamo_id',
    incremental_strategy='delete+insert'
) }}

SELECT prestamo_id, fecha, dias
FROM {{ ref('stg_prestamos') }}

{% if is_incremental() %}
WHERE fecha >= (SELECT MAX(fecha) FROM {{ this }})
{% endif %}
```

- `materialized='incremental'`: el modelo es una tabla que se actualiza por lotes.
- `unique_key`: la columna que identifica cada fila. Si llega una clave que ya existe, se reemplaza.
- `incremental_strategy='delete+insert'`: primero borra en la tabla las claves del lote y luego las inserta.
- `{% if is_incremental() %} ... {% endif %}`: el filtro solo se aplica cuando la tabla **ya existe**. La primera vez no hay filtro y se carga todo. `{% %}` es la forma de Jinja de escribir un «si».
- `{{ this }}`: la tabla de **este mismo** modelo, tal como quedó en la ejecución anterior.

Para obligar una reconstrucción completa:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select nombre_del_modelo --full-refresh
```

## Ejemplo ejecutable: lo que hace dbt por dentro

Con otros datos. Ejecútalo en pgAdmin, en una pestaña nueva de cualquier base:

```sql
CREATE TEMP TABLE prestamos_origen_inc (prestamo_id INTEGER PRIMARY KEY, fecha DATE NOT NULL, dias INTEGER NOT NULL);
INSERT INTO prestamos_origen_inc VALUES (1, '2026-11-01', 7), (2, '2026-11-02', 14);

-- Primera ejecución: carga completa
CREATE TEMP TABLE prestamos_inc AS SELECT * FROM prestamos_origen_inc;

-- En el origen se corrige el préstamo 2 y llega el 3
UPDATE prestamos_origen_inc SET dias = 10 WHERE prestamo_id = 2;
INSERT INTO prestamos_origen_inc VALUES (3, '2026-11-03', 7);

-- Ejecución incremental: el lote son las filas desde la última fecha cargada
CREATE TEMP TABLE lote_inc AS
SELECT * FROM prestamos_origen_inc
WHERE fecha >= (SELECT MAX(fecha) FROM prestamos_inc);

DELETE FROM prestamos_inc WHERE prestamo_id IN (SELECT prestamo_id FROM lote_inc);
INSERT INTO prestamos_inc SELECT * FROM lote_inc;

SELECT * FROM prestamos_inc ORDER BY prestamo_id;
```

Resultado: `1 | 7`, `2 | 10` y `3 | 7`. El lote tuvo 2 filas (el 2 corregido y el 3 nuevo). El préstamo 1 no se tocó, y el 2 no quedó duplicado.

## Tu práctica (3 pasos)

**Archivos de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Modelo incremental (lo ejecuta dbt) | `Unidad 9/ventas_analiticas/models/` | `fct_ventas_incremental_224.sql` |
| Consultas de pgAdmin | `Unidad 9/` | `224_consultas_pgadmin.sql` |

Las consultas de pgAdmin van en la base **`northwind`**.

**Paso 1. Crea el modelo y haz la primera carga.** En `fct_ventas_incremental_224.sql`: `config` incremental con `unique_key='fila_id'` y `delete+insert`; todas las columnas de `fct_ventas_219` con `ref()`; y el filtro `is_incremental()` por `fecha`, como en el ejemplo. Ejecuta:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select fct_ventas_incremental_224
```

En pgAdmin, cuenta filas y suma el importe de `dbt_diego_dev.fct_ventas_incremental_224`. Esperado: **4 | 85.00**.

**Paso 2. Llega un lote con un cambio.** En `224_consultas_pgadmin.sql`, sobre `raw_dbt_diego.ventas_fuente_217`:

1. Inserta `('F08', '2026-09-04', 'P01', 'papeleria', '4', '10.00')`.
2. Con `UPDATE`, cambia la `cantidad_texto` de `F04` a `'3'`. El importe de F04 pasa de 40.00 a 60.00.

Ejecuta otra vez el `dbt run` del paso 1. Vuelve a contar y sumar. Esperado: **5 | 145.00**, con **una sola** fila F04 de importe **60.00**.

**Paso 3. Compara con una reconstrucción completa.** Ejecuta el mismo comando con `--full-refresh` y vuelve a contar y sumar. Esperado: **5 | 145.00**, igual que la incremental. Escribe ambos resultados en un comentario al final de `224_consultas_pgadmin.sql`.

Al final, deja la fuente como estaba: borra `F08`, regresa la cantidad de `F04` a `'2'` y ejecuta el modelo con `--full-refresh`. Esperado: **4 | 85.00**.

## Preguntas de comprensión

1. En el paso 2, ¿qué filas tomó el lote y por qué F04 no quedó duplicada?
2. ¿Para qué sirve comparar con `--full-refresh` si la incremental ya dio un resultado?
3. Si en vez de F04 hubieras cambiado F01 (del 1 de septiembre), ¿la carga incremental habría tomado el cambio? ¿Cómo lo resolverías?

**Lo que repasas:** idempotencia y ventana de reproceso (190, 192), *upsert* (191), materialización como tabla (223), `ref()` (217) y conciliación de totales (206).
