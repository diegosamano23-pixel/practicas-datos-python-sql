# Ejercicio 215. Capas analíticas

## La idea (una sola)

Un flujo analítico suele organizar los datos por capas. Cada capa tiene una responsabilidad para que sea más fácil rastrear de dónde salió un resultado y corregirlo si algo falla.

1. **Fuente (`source`):** conserva los datos tal como llegaron.
2. **Preparación (`staging`):** les da tipos y nombres consistentes y realiza limpiezas sencillas.
3. **Intermedia (`intermediate`):** aplica reglas reutilizables, como calcular el importe de una línea.
4. **Mart (`mart`):** presenta una tabla resumida y lista para responder una pregunta del negocio.

La capa de arriba se construye a partir de la anterior. Si el importe del reporte está mal, puedes rastrear el recorrido desde el mart hasta las filas fuente.

## Sintaxis nueva

`CREATE TEMP TABLE ... AS SELECT` crea una tabla temporal con el resultado de una consulta:

```sql
CREATE TEMP TABLE tabla_preparada AS
SELECT columna_a, columna_b
FROM tabla_fuente;
```

La tabla temporal existe en la sesión de PostgreSQL donde se creó. En este ejercicio cada capa será una tabla temporal para poder ver los datos de cada paso.

Para convertir texto con espacios en un valor limpio y tipado, puedes combinar funciones:

```sql
NULLIF(BTRIM(cantidad_texto), '')::INTEGER
```

- `BTRIM(...)` quita espacios al inicio y al final.
- `NULLIF(valor, '')` convierte el texto vacío en `NULL`.
- `::INTEGER` convierte el texto restante a entero. Si el texto no representa un entero, PostgreSQL marca un error.

## Ejemplo ejecutable

Una tienda recibe el archivo de ventas con cantidades y precios como texto. Ejecuta el ejemplo completo en una pestaña nueva de pgAdmin:

```sql
-- SOURCE: datos recibidos sin modificar
CREATE TEMP TABLE ventas_fuente_demo (
    fila_id TEXT,
    fecha_texto TEXT,
    producto_texto TEXT,
    cantidad_texto TEXT,
    precio_texto TEXT
);

INSERT INTO ventas_fuente_demo
VALUES
    ('F01', '2026-09-01', 'Cuaderno', ' 2 ', '10.00'),
    ('F02', '2026-09-01', 'Pluma', '3', '5.00');

-- STAGING: tipos y textos preparados
CREATE TEMP TABLE stg_ventas_demo AS
SELECT
    fila_id,
    fecha_texto::DATE AS fecha,
    BTRIM(producto_texto) AS producto,
    NULLIF(BTRIM(cantidad_texto), '')::INTEGER AS cantidad,
    NULLIF(BTRIM(precio_texto), '')::NUMERIC(10, 2) AS precio_unitario
FROM ventas_fuente_demo;

-- INTERMEDIATE: regla reutilizable para calcular el importe de cada fila
CREATE TEMP TABLE int_ventas_demo AS
SELECT
    fila_id,
    fecha,
    producto,
    cantidad,
    precio_unitario,
    cantidad * precio_unitario AS importe
FROM stg_ventas_demo;

-- MART: resumen que responde cuánto se vendió por día
CREATE TEMP TABLE mart_ventas_diarias_demo AS
SELECT fecha, SUM(importe) AS importe_diario
FROM int_ventas_demo
GROUP BY fecha;

SELECT * FROM ventas_fuente_demo;
SELECT * FROM stg_ventas_demo;
SELECT * FROM int_ventas_demo;
SELECT * FROM mart_ventas_diarias_demo;
```

Resultados: la fuente conserva `' 2 '` como texto; staging muestra `2` como entero; intermediate calcula los importes por fila (`20.00` y `15.00`); el mart muestra un importe diario de **35.00**.

## Tu práctica (4 pasos)

Guarda el script como `215_capas_analiticas.sql` en la carpeta `Unidad 9`.

**Paso 1. Fuente.** Crea `ventas_fuente_215` con los campos `fila_id`, `fecha_texto`, `producto_id_texto`, `categoria_texto`, `cantidad_texto` y `precio_texto`, todos como `TEXT`. Inserta estas cuatro filas:

| fila_id | fecha_texto | producto_id_texto | categoria_texto | cantidad_texto | precio_texto |
| --- | --- | --- | --- | ---: | ---: |
| F01 | 2026-09-01 | P01 | papeleria | 2 | 10.00 |
| F02 | 2026-09-01 | P02 | papeleria | 3 | 5.00 |
| F03 | 2026-09-02 | P01 | papeleria | 1 | 10.00 |
| F04 | 2026-09-02 | P03 | oficina | 2 | 20.00 |

Esta es la fuente de práctica: consérvala y construye las capas posteriores a partir de ella.

**Paso 2. Staging.** Crea `stg_ventas_215` con `CREATE TEMP TABLE ... AS SELECT`. Convierte la fecha a `DATE`, la cantidad a `INTEGER` y el precio a `NUMERIC(10, 2)`. Limpia espacios de los textos y conserva la fila de origen para rastrearla.

**Paso 3. Intermediate.** Crea `int_ventas_215` a partir de staging. Conserva una fila por línea de venta, incluyendo fecha y categoría, y calcula `importe` como cantidad por precio unitario.

**Paso 4. Mart.** Crea `mart_ventas_diarias_215`, agrupando por fecha y categoría y sumando `importe`. Ordena por fecha y categoría. Debes obtener:

| fecha | categoria | importe_diario |
| --- | --- | ---: |
| 2026-09-01 | papeleria | 35.00 |
| 2026-09-02 | oficina | 40.00 |
| 2026-09-02 | papeleria | 10.00 |

El total del mart debe ser **85.00**, igual que el total de `int_ventas_215`.

## Preguntas de comprensión

1. ¿Por qué se conserva la fuente sin transformarla?
2. ¿Qué cambio pertenece a staging y qué cálculo pertenece a intermediate?
3. ¿Por qué el mart tiene menos filas que las capas anteriores?
4. Si el total del mart no coincide con el de intermediate, ¿qué capas compararías para encontrar dónde se produjo la diferencia?

**Lo que repasas:** lectura y conversión de datos (11–13, 108–110), cálculos por fila (86), `GROUP BY` (41), granularidad (205) y métricas (211).
