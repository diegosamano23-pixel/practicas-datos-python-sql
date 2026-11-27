# Ejercicio 223. Materializaciones: vista o tabla

## La idea (una sola)

Hasta ahora todos tus modelos se crearon como **vistas** (216). Una vista guarda **la consulta**, no los datos: cada vez que la consultas, PostgreSQL vuelve a leer la fuente. dbt también puede crear un modelo como **tabla**: ejecuta la consulta una vez y **guarda el resultado**.

| | Vista (`view`) | Tabla (`table`) |
| --- | --- | --- |
| Qué guarda | La consulta | Las filas del resultado |
| Datos nuevos en la fuente | Se ven de inmediato | No se ven hasta el siguiente `dbt run` |
| Costo al consultar | Recalcula cada vez | Lee lo ya calculado |
| Espacio en disco | Casi nada | Ocupa lo que ocupen las filas |

Ninguna es «mejor» siempre. La regla de este ejercicio: **no afirmes que algo es más rápido sin medirlo**.

**Por qué se usa en equipos reales:** los modelos pesados que se consultan mucho (por ejemplo, el que alimenta un tablero) suelen ser tablas, y los ligeros, vistas. La decisión se justifica con mediciones y con cada cuánto deben actualizarse los datos.

## Sintaxis nueva

La materialización se elige en la **primera línea** del modelo, con `config`:

```sql
{{ config(materialized='table') }}

SELECT prestamo_id, dias
FROM {{ ref('fct_prestamos') }}
```

Sin esa línea, el modelo usa la vista, que es la opción predeterminada de tu proyecto.

## Ejemplo ejecutable: vista frente a tabla

Con otros datos. Ejecútalo en pgAdmin, en una pestaña nueva de cualquier base:

```sql
CREATE TEMP TABLE prestamos_mat_demo (prestamo_id INTEGER PRIMARY KEY, dias INTEGER NOT NULL);
INSERT INTO prestamos_mat_demo VALUES (1, 7), (2, 14), (3, 7);

-- Vista: guarda la consulta
CREATE TEMP VIEW v_prestamos_demo AS
SELECT prestamo_id, dias FROM prestamos_mat_demo;

-- Tabla: guarda el resultado de este momento
CREATE TEMP TABLE t_prestamos_demo AS
SELECT prestamo_id, dias FROM prestamos_mat_demo;

-- Llega un préstamo nuevo a la fuente
INSERT INTO prestamos_mat_demo VALUES (4, 21);

SELECT (SELECT COUNT(*) FROM v_prestamos_demo) AS en_vista,
       (SELECT COUNT(*) FROM t_prestamos_demo) AS en_tabla;
```

Resultado: `4 | 3`. La vista ya ve el préstamo 4; la tabla sigue con la foto de antes. En dbt, «volver a tomar la foto» es ejecutar `dbt run`.

## Tu práctica (3 pasos)

**Archivos de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Modelo como tabla (lo ejecuta dbt) | `Unidad 9/ventas_analiticas/models/` | `fct_ventas_tabla_223.sql` |
| Consultas de pgAdmin | `Unidad 9/` | `223_consultas_pgadmin.sql` |
| Tus mediciones y conclusión | `Unidad 9/` | `223_comparacion.md` |

Las consultas de pgAdmin van en la base **`northwind`**.

**Paso 1. Crea el modelo como tabla.** En `fct_ventas_tabla_223.sql`, escribe `config` con `materialized='table'` y un `SELECT` de todas las columnas de `fct_ventas_219`, con `ref()`. Ejecuta:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select fct_ventas_tabla_223
```

En pgAdmin, dentro de `northwind` → `Schemas` → `dbt_diego_dev`, debe aparecer en **Tables**, no en **Views**. Cuenta sus filas: **4**.

**Paso 2. Compara qué ve cada una.** En `223_consultas_pgadmin.sql`:

1. Inserta en `raw_dbt_diego.ventas_fuente_217` la línea `('F07', '2026-09-03', 'P03', 'oficina', '1', '20.00')`.
2. Cuenta las filas de `dbt_diego_dev.fct_ventas_219` (vista) y de `dbt_diego_dev.fct_ventas_tabla_223` (tabla). Esperado: **5** y **4**.
3. Ejecuta otra vez el `dbt run` del paso 1 y vuelve a contar la tabla. Esperado: **5**.

**Paso 3. Mide antes de concluir.** Ejecuta en pgAdmin, **tres veces cada una**:

```sql
SELECT SUM(importe) FROM dbt_diego_dev.fct_ventas_219;
SELECT SUM(importe) FROM dbt_diego_dev.fct_ventas_tabla_223;
```

Ejecuta una consulta a la vez: selecciónala y presiona F5. En la pestaña **Messages**, anota los milisegundos de cada ejecución en `223_comparacion.md` y escribe una conclusión de 2 o 3 líneas.

Al final, borra `F07` con un `DELETE` en el mismo archivo de pgAdmin y vuelve a ejecutar el `dbt run` del paso 1. La tabla debe regresar a **4** filas.

## Preguntas de comprensión

1. Después de insertar F07, ¿por qué la vista mostró 5 filas y la tabla 4?
2. ¿Qué hay que hacer para que la tabla muestre los datos nuevos? ¿Qué riesgo hay si alguien lo olvida?
3. Con tus mediciones, ¿puedes afirmar que la tabla es más rápida? ¿Qué necesitarías para afirmarlo?

**Lo que repasas:** modelos y `dbt run` (216), `ref()` (217), hechos de ventas (219) y fuente (215).
