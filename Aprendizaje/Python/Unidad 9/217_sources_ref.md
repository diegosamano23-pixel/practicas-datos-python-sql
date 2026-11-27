# Ejercicio 217. sources y ref

## La idea (una sola)

Un modelo dbt recibe datos de otro lugar y puede servir de entrada para modelos posteriores. dbt necesita conocer esas relaciones para construir el flujo en el orden correcto.

- `source()` apunta a una tabla que ya existe en PostgreSQL y que dbt no crea. La declaras en un archivo YAML.
- `ref()` apunta a otro modelo dbt. dbt resuelve su ubicación y registra que el modelo actual depende de él.

El recorrido será:

```text
tabla existente en PostgreSQL → source() → staging → ref() → intermediate → ref() → mart
```

No escribirás nombres de esquemas y tablas directamente dentro de los modelos SQL. La declaración de `source()` y las funciones `ref()` permiten que dbt complete esas referencias y construya el orden de ejecución. ([Documentación oficial de `source()`](https://docs.getdbt.com/reference/dbt-jinja-functions/source), [documentación oficial de `ref()`](https://docs.getdbt.com/reference/dbt-jinja-functions/ref))

## Sintaxis nueva

**1. Declarar una fuente en YAML.** Crea un archivo dentro de `models`, por ejemplo `fuentes_ventas.yml`:

```yaml
version: 2

sources:
  - name: ventas_operativas
    schema: raw_dbt_diego
    tables:
      - name: ventas_fuente_217
```

- `name: ventas_operativas` es el nombre lógico que usarás en dbt.
- `schema: raw_dbt_diego` indica el esquema real de PostgreSQL donde está la tabla.
- `tables` declara las tablas existentes dentro de ese esquema.

En un modelo SQL, se usa la fuente con dos nombres: el de la declaración y el de la tabla:

```sql
SELECT *
FROM {{ source('ventas_operativas', 'ventas_fuente_217') }}
```

**2. Referenciar un modelo dbt.** Para leer otro modelo del mismo proyecto:

```sql
SELECT *
FROM {{ ref('stg_ventas_217') }}
```

`source()` y `ref()` usan la sintaxis de Jinja `{{ ... }}`. dbt reemplaza cada llamada por el nombre completo que corresponde a la conexión. Además, registra las dependencias; `ref()` permite que dbt construya los modelos en el orden necesario.

## Ejemplo ejecutable

Si ya declaraste `ventas_operativas` en YAML, un modelo puede leer la fuente así:

```sql
-- models/stg_ventas_demo.sql
SELECT
    fila_id,
    fecha_texto::DATE AS fecha,
    BTRIM(categoria_texto) AS categoria,
    NULLIF(BTRIM(cantidad_texto), '')::INTEGER AS cantidad,
    NULLIF(BTRIM(precio_texto), '')::NUMERIC(10, 2) AS precio_unitario
FROM {{ source('ventas_operativas', 'ventas_fuente_217') }}
```

Y un modelo posterior puede usar la salida de staging:

```sql
-- models/int_ventas_demo.sql
SELECT
    fila_id,
    fecha,
    categoria,
    cantidad,
    precio_unitario,
    cantidad * precio_unitario AS importe
FROM {{ ref('stg_ventas_demo') }}
```

El primer modelo depende de una tabla administrada fuera de dbt. El segundo depende del primer modelo. dbt reconoce esas relaciones y las incorpora a su grafo de dependencias.

Para ejecutar un modelo junto con sus dependencias anteriores, se usa `+` antes del nombre:

```powershell
dbt run --select "+int_ventas_demo"
```

`+int_ventas_demo` selecciona `int_ventas_demo` y sus modelos ascendentes, como staging. El `+` no hace que dbt cree la tabla fuente: esa tabla debe existir previamente en PostgreSQL. ([Operadores de dependencias](https://docs.getdbt.com/reference/node-selection/graph-operators))

## Tu práctica (5 pasos)

Continúa en el proyecto `ventas_analiticas` del ejercicio 216 y usa el mismo entorno `.venv_dbt`. No necesitas instalar paquetes nuevos.

**Paso 1. Crear la tabla fuente en PostgreSQL.** En pgAdmin, dentro de la base `northwind`, ejecuta este SQL:

```sql
CREATE SCHEMA IF NOT EXISTS raw_dbt_diego;

CREATE TABLE IF NOT EXISTS raw_dbt_diego.ventas_fuente_217 (
    fila_id TEXT PRIMARY KEY,
    fecha_texto TEXT NOT NULL,
    producto_id_texto TEXT NOT NULL,
    categoria_texto TEXT NOT NULL,
    cantidad_texto TEXT NOT NULL,
    precio_texto TEXT NOT NULL
);

INSERT INTO raw_dbt_diego.ventas_fuente_217
    (fila_id, fecha_texto, producto_id_texto, categoria_texto, cantidad_texto, precio_texto)
VALUES
    ('F01', '2026-09-01', 'P01', 'papeleria', '2', '10.00'),
    ('F02', '2026-09-01', 'P02', 'papeleria', '3', '5.00'),
    ('F03', '2026-09-02', 'P01', 'papeleria', '1', '10.00'),
    ('F04', '2026-09-02', 'P03', 'oficina', '2', '20.00')
ON CONFLICT (fila_id) DO UPDATE SET
    fecha_texto = EXCLUDED.fecha_texto,
    producto_id_texto = EXCLUDED.producto_id_texto,
    categoria_texto = EXCLUDED.categoria_texto,
    cantidad_texto = EXCLUDED.cantidad_texto,
    precio_texto = EXCLUDED.precio_texto;
```

`raw_dbt_diego` separa la tabla de entrada de los modelos que dbt construye en `dbt_diego_dev`. La tabla fuente es permanente: las tablas `TEMP` de ejercicios anteriores solo son visibles en la sesión que las creó, mientras que dbt abre otra conexión.

La tabla tiene estos cuatro registros:

| fila_id | fecha_texto | producto_id_texto | categoria_texto | cantidad_texto | precio_texto |
| --- | --- | --- | --- | ---: | ---: |
| F01 | 2026-09-01 | P01 | papeleria | 2 | 10.00 |
| F02 | 2026-09-01 | P02 | papeleria | 3 | 5.00 |
| F03 | 2026-09-02 | P01 | papeleria | 1 | 10.00 |
| F04 | 2026-09-02 | P03 | oficina | 2 | 20.00 |

Esta tabla es la fuente existente. dbt la leerá, pero no la va a crear ni modificar.

**Paso 2. Declarar la fuente.** Dentro de `ventas_analiticas/models`, crea `fuentes_ventas.yml`. Declara el nombre lógico `ventas_operativas`, el esquema real `raw_dbt_diego` y la tabla `ventas_fuente_217`.

**Paso 3. Crear staging.** Crea `models/stg_ventas_217.sql`. Lee la fuente con `source('ventas_operativas', 'ventas_fuente_217')`. Convierte la fecha, cantidad y precio a sus tipos adecuados; limpia espacios y conserva `fila_id`.

**Paso 4. Crear los modelos siguientes.** Crea:

- `models/int_ventas_217.sql`, que lee staging con `ref('stg_ventas_217')` y calcula el importe de cada línea.
- `models/mart_ventas_217.sql`, que lee intermediate con `ref('int_ventas_217')`, agrupa por fecha y categoría y suma el importe.

No escribas `raw_dbt_diego.ventas_fuente_217`, `dbt_diego_dev.stg_ventas_217` ni otros nombres de esquema dentro de los modelos. Usa las llamadas `source()` y `ref()`.

**Paso 5. Ejecutar y revisar el orden.** Desde la carpeta `ventas_analiticas`, ejecuta el modelo final con sus dependencias:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select "+mart_ventas_217"
```

En los mensajes de dbt, comprueba que staging se ejecute antes que intermediate y que intermediate se ejecute antes que mart. La tabla fuente debe estar ya creada en PostgreSQL.

El resultado de `mart_ventas_217` debe tener tres filas:

| fecha | categoria | importe_diario |
| --- | --- | ---: |
| 2026-09-01 | papeleria | 35.00 |
| 2026-09-02 | oficina | 40.00 |
| 2026-09-02 | papeleria | 10.00 |

El total debe ser **85.00**.

## Preguntas de comprensión

1. ¿Cuál es la diferencia entre `source()` y `ref()`? ¿Cuál de las dos crea una relación de dependencia entre modelos del proyecto?
2. ¿Por qué la tabla declarada con `source()` debe existir antes de ejecutar dbt?
3. ¿Qué función cumple el signo `+` antes de `mart_ventas_217`?
4. Si escribes un nombre de esquema directamente dentro del SQL del modelo, ¿qué ventaja de `source()` o `ref()` perderías?

**Lo que repasas:** capas analíticas (215), modelo dbt y `dbt run` (216), CTE y conversiones de tipos, fuente y linaje. 
