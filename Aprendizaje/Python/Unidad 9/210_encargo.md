# Ejercicio 210. Uniones que multiplican filas (fanout)

## La idea (una sola)

Cuando unes una tabla con **una fila por cosa** (un pedido) con otra que tiene **varias filas por esa cosa** (sus líneas), la fila de la primera se **repite** una vez por cada coincidencia. Si después sumas una medida de la primera tabla, la sumas repetida. A eso se le llama **fanout** (las filas «se abren en abanico»).

- Ya lo viste en el 208: con la «Pluma negra» duplicada, 4 filas pasaban a 6 y 627.00 a 699.00.
- **Cómo detectarlo:** contar filas y sumar la medida **antes** y **después** del `JOIN`. Si no coinciden, hay fanout.
- **Cómo corregirlo:** llevar la tabla de muchas filas al **grano** de la otra **antes** de unir: primero `GROUP BY`, después `JOIN`.
- **Por qué importa en equipos reales:** el error no da ningún mensaje. La consulta funciona y el número sale inflado, y así puede llegar a un reporte.

## Sintaxis (repaso)

No hay instrucciones nuevas. Combinas `WITH` (ejercicio 68), `GROUP BY` y `JOIN`:

```sql
WITH resumen AS (
    SELECT clave, SUM(medida) AS total
    FROM tabla_de_muchas_filas
    GROUP BY clave              -- ahora hay una fila por clave
)
SELECT ...
FROM tabla_de_una_fila AS t
INNER JOIN resumen AS r ON t.clave = r.clave;
```

## Ejemplo ejecutable

Un gimnasio: cada socio paga una cuota mensual y hace varias visitas. Ejecútalo en una pestaña nueva.

```sql
CREATE TEMP TABLE socios_demo (
    socio_id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    cuota NUMERIC(10, 2) NOT NULL
);
INSERT INTO socios_demo VALUES (1, 'Ana', 500.00), (2, 'Luis', 300.00);

CREATE TEMP TABLE visitas_demo3 (
    visita_id INTEGER PRIMARY KEY,
    socio_id INTEGER NOT NULL REFERENCES socios_demo(socio_id),
    minutos INTEGER NOT NULL
);
INSERT INTO visitas_demo3 VALUES (1, 1, 60), (2, 1, 45), (3, 1, 30), (4, 2, 50);

-- 1) Con fanout: las cuotas reales suman 800.00
SELECT COUNT(*) AS filas, SUM(s.cuota) AS cuotas
FROM socios_demo AS s
INNER JOIN visitas_demo3 AS v ON s.socio_id = v.socio_id;
```

Resultado: `4 | 1800.00`. La cuota de Ana (500.00) aparece en sus 3 visitas, así que se suma 3 veces: 500 × 3 + 300 = 1800.

```sql
-- 2) Corregido: primero una fila por socio, después el JOIN
WITH visitas_por_socio AS (
    SELECT socio_id, COUNT(*) AS visitas, SUM(minutos) AS minutos
    FROM visitas_demo3
    GROUP BY socio_id
)
SELECT s.nombre, s.cuota, vs.visitas, vs.minutos
FROM socios_demo AS s
INNER JOIN visitas_por_socio AS vs ON s.socio_id = vs.socio_id
ORDER BY s.nombre;
```

Resultado: `Ana | 500.00 | 3 | 135` y `Luis | 300.00 | 1 | 50`. Las cuotas suman 800.00, lo correcto.

## Tu práctica (3 pasos)

Guarda el script como `210_fanout.sql` en la carpeta `Unidad 9`.

**Paso 1. Tablas y cifras de control.** El envío se cobra **una vez por pedido**.

- `pedidos_210 (pedido_id, cliente, envio)`, con `pedido_id` como clave primaria y `envio` como `NUMERIC(10, 2)`:

  | pedido_id | cliente | envio |
  | ---: | --- | ---: |
  | 701 | Ana | 50.00 |
  | 702 | Luis | 30.00 |
  | 703 | Ana | 40.00 |

- `lineas_210 (pedido_id, linea, producto, importe)`, con clave `(pedido_id, linea)` y `REFERENCES` a `pedidos_210(pedido_id)`:

  | pedido_id | linea | producto | importe |
  | ---: | ---: | --- | ---: |
  | 701 | 1 | Cuaderno | 70.00 |
  | 701 | 2 | Pluma | 24.00 |
  | 701 | 3 | Regla | 18.00 |
  | 702 | 1 | Mochila | 450.00 |
  | 703 | 1 | Pluma | 12.00 |
  | 703 | 2 | Cuaderno | 35.00 |

Calcula las cifras de control en cada tabla por separado: `pedidos_210` → **3 filas y 120.00 de envío**; `lineas_210` → **6 filas y 609.00 de importe**.

**Paso 2. Provoca el fanout.** Une las dos tablas por `pedido_id` y calcula en una consulta `COUNT(*)`, `SUM(envio)` y `SUM(importe)`. Esperado: **6 | 260.00 | 609.00**. Después agrupa por `cliente` solo `SUM(envio)`: Ana 230.00 (mal: su envío real es 90.00) y Luis 30.00 (bien solo porque su único pedido tiene una línea).

**Paso 3. Corrige.** Con `WITH`, resume `lineas_210` a **una fila por pedido** (número de líneas e importe de productos) y únelo con `pedidos_210`.

1. Totales: **3 | 120.00 | 609.00**, igual que las cifras de control.
2. Por cliente: Ana → envío 90.00 y productos 159.00; Luis → envío 30.00 y productos 450.00.

## Preguntas de comprensión

1. En el paso 2, ¿por qué el envío del pedido 701 se sumó 3 veces?
2. En el mismo paso, ¿por qué `SUM(importe)` sí dio 609.00 y `SUM(envio)` no dio 120.00?
3. En el paso 3, ¿a qué grano dejaste las líneas antes del `JOIN` y por qué eso evita el fanout?

**Lo que repasas:** granularidad (205), clave compuesta y `REFERENCES` (205, 207), el fanout del 208, `WITH` (68), `GROUP BY` con `SUM` y `COUNT`, y la conciliación de cifras (206).
