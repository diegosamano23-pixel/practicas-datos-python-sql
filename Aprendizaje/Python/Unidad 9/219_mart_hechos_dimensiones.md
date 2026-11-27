# Ejercicio 219. Mart de hechos y dimensiones

## La idea (una sola)

En un esquema estrella, la tabla de **hechos** guarda eventos o medidas con una granularidad definida. Las **dimensiones** guardan el contexto que permite describir y agrupar esos hechos.

En esta práctica:

- Una fila de `fct_ventas_219` representa **una línea de venta** identificada por `fila_id`; guarda fecha, producto, unidades e importe.
- Una fila de `dim_producto_219` representa **un producto**; guarda su categoría.
- Varias líneas de venta pueden apuntar al mismo producto. Al unirlas, la dimensión debe aportar como máximo una fila por `producto_id` para no multiplicar los hechos.

```text
dim_producto_219 (una fila por producto)
              1 ───────── * fct_ventas_219 (una fila por línea)
```

## Sintaxis nueva

Para construir la dimensión desde las ventas, `SELECT DISTINCT` conserva una copia de cada combinación de producto y categoría:

```sql
SELECT DISTINCT producto_id, categoria
FROM {{ ref('stg_ventas_217') }}
```

Antes de usar esa combinación como una dimensión de producto, comprueba que un mismo producto no tenga categorías contradictorias:

```sql
SELECT producto_id, COUNT(DISTINCT categoria) AS categorias
FROM {{ ref('stg_ventas_217') }}
GROUP BY producto_id
HAVING COUNT(DISTINCT categoria) > 1
```

En esta práctica, la comprobación debe devolver **cero filas**. Si devolviera alguna, no podríamos escoger una categoría automáticamente sin investigar el dato.

## Ejemplo ejecutable

Una librería registra líneas vendidas y un catálogo de artículos:

```text
ventas (linea_id, articulo_id, unidades, importe)
articulos (articulo_id, categoria)
```

La tabla de ventas contiene varias líneas para el artículo A01. En el catálogo A01 debe aparecer una sola vez. Para calcular unidades e importe por categoría, se une la tabla de hechos con la dimensión por `articulo_id` y luego se agrupa por categoría.

Si A01 aparece dos veces en el catálogo, cada venta suya coincidiría con las dos filas y el `JOIN` duplicaría sus importes. Por eso, antes de confiar en el reporte, se verifica que la dimensión tenga una fila por producto y que el conteo del `JOIN` no aumente las cuatro líneas de venta.

### Versión ejecutable del ejemplo

Ejecútala en pgAdmin, en una pestaña nueva. Usa tablas temporales y otros datos, no los del proyecto dbt.

```sql
CREATE TEMP TABLE stg_libreria_demo (
    linea_id TEXT PRIMARY KEY,
    articulo_id TEXT NOT NULL,
    categoria TEXT NOT NULL,
    unidades INTEGER NOT NULL,
    importe NUMERIC(10, 2) NOT NULL
);

INSERT INTO stg_libreria_demo (linea_id, articulo_id, categoria, unidades, importe)
VALUES
    ('L1', 'A01', 'novela', 2, 100.00),
    ('L2', 'A01', 'novela', 1, 50.00),
    ('L3', 'A02', 'ciencia', 3, 90.00),
    ('L4', 'A03', 'novela', 1, 40.00);

-- 1) ¿Algún artículo tiene dos categorías? Debe devolver cero filas
SELECT articulo_id, COUNT(DISTINCT categoria) AS categorias
FROM stg_libreria_demo
GROUP BY articulo_id
HAVING COUNT(DISTINCT categoria) > 1;

-- 2) Dimensión: una fila por artículo
CREATE TEMP TABLE dim_articulo_demo AS
SELECT DISTINCT articulo_id, categoria
FROM stg_libreria_demo;

SELECT * FROM dim_articulo_demo ORDER BY articulo_id;

-- 3) Hechos + dimensión: el conteo de líneas debe seguir siendo 4
SELECT d.categoria,
       COUNT(*) AS lineas,
       SUM(s.unidades) AS unidades,
       SUM(s.importe) AS importe
FROM stg_libreria_demo AS s
INNER JOIN dim_articulo_demo AS d ON s.articulo_id = d.articulo_id
GROUP BY d.categoria
ORDER BY d.categoria;
```

Resultados: la comprobación 1 no devuelve filas; la dimensión tiene 3 filas (A01 novela, A02 ciencia, A03 novela); el reporte da ciencia 1 | 3 | 90.00 y novela 3 | 4 | 190.00. Las líneas suman **4**, igual que la tabla de ventas: el `JOIN` no multiplicó filas.

## Tu práctica (5 pasos)

Continúa en `ventas_analiticas`; usa la fuente y los modelos de los ejercicios anteriores. No necesitas instalar paquetes nuevos ni crear otra tabla fuente.

**Paso 1. Revisa la categoría por producto.** Con `stg_ventas_217`, ejecuta la comprobación de categorías del ejemplo. Debe devolver **cero filas**.

**Paso 2. Crea la dimensión.** Crea `models/dim_producto_219.sql`. Debe devolver una fila por `producto_id` con `categoria`. Usa `ref('stg_ventas_217')`.

**Paso 3. Declara la granularidad de los hechos.** Crea `models/fct_ventas_219.sql` a partir de `int_ventas_217`. Conserva `fila_id`, fecha, producto, cantidad, precio unitario e importe. Escribe como comentario que la granularidad es **una fila por línea de venta**.

**Paso 4. Ejecuta los modelos con sus dependencias.** Desde `ventas_analiticas`, ejecuta:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select "+dim_producto_219 +fct_ventas_219"
```

Comprueba que ambos modelos terminen correctamente.

**Paso 5. Consulta el mart de hechos.** Une `fct_ventas_219` con `dim_producto_219` por `producto_id`, agrupa por categoría y suma unidades e importe. Debes obtener:

| categoria | unidades_vendidas | importe_total |
| --- | ---: | ---: |
| oficina | 2 | 40.00 |
| papeleria | 6 | 45.00 |

El `JOIN` debe conservar las **4 líneas** de hechos. Las unidades suman **8** y el importe **85.00**, igual que en el modelo de intermediate.

## Preguntas de comprensión

1. ¿Qué representa una fila de `fct_ventas_219` y qué representa una fila de `dim_producto_219`?
2. ¿Qué podría pasar con el importe si `dim_producto_219` tuviera dos filas para un `producto_id`?
3. ¿Por qué se conserva `fila_id` en la tabla de hechos?
4. ¿Por qué categoría pertenece a la dimensión y cantidad e importe pertenecen a la tabla de hechos?

**Lo que repasas:** granularidad (205), hechos y dimensiones (206), esquema estrella (207), `DISTINCT`, `JOIN`, `GROUP BY`, fuentes y referencias dbt (217–218).
