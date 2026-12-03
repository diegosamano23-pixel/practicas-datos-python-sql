# Ejercicio 244. Primera medida DAX: suma y conteo distinto

En el 243 hiciste medidas con `SUM`. Ahora toca **contar**, y en BI casi nunca se cuentan filas: se cuentan **cosas distintas**, como pedidos, clientes o productos. Tu Ficha C del 228 ya lo decía: un pedido es `(origen, pedido_id)`, no solo `pedido_id`. Aquí lo llevas a DAX y lo reconcilias con SQL.

## La idea (una sola)

| Qué cuentas | Función DAX | Equivalente SQL | En tu almacén |
| --- | --- | --- | --- |
| Filas (líneas de venta) | `COUNTROWS(tabla)` | `COUNT(*)` | 9 |
| Valores distintos de **una** columna | `DISTINCTCOUNT(tabla[columna])` | `COUNT(DISTINCT columna)` | — |

`DISTINCTCOUNT` recibe **una sola columna**. Si la clave tiene dos partes, como `(origen, pedido_id)`, primero se juntan en una columna calculada y después se cuenta esa columna.

**Un conteo distinto no es aditivo:** el total **no** siempre es la suma de las filas. Si el mismo `pedido_id` aparece en dos canales, cuenta una vez en cada canal, pero una sola vez en el total. Por eso la fila de total la calcula la medida otra vez, sobre todas las filas, y no la suma.

**Por qué importa en equipos reales:** «¿cuántos pedidos tuvimos?» es una de las preguntas más comunes, y contar con la clave incompleta da una cifra que parece correcta. Reconciliar el conteo con SQL es lo que da confianza en el tablero.

**Términos nuevos:**
- **Conteo distinto:** cuántos valores diferentes hay en una columna. En DAX es `DISTINCTCOUNT` y en SQL, `COUNT(DISTINCT ...)`.
- **Medida no aditiva:** una medida cuyo total no es la suma de sus partes, como un conteo distinto o una razón.
- **Clave compuesta:** una clave formada por varias columnas, como `(origen, pedido_id)`.

## Sintaxis DAX nueva

```text
Líneas = COUNTROWS(fct_ventas_p6)
Pedidos = DISTINCTCOUNT(fct_ventas_p6[pedido_clave])
pedido_clave = fct_ventas_p6[origen] & "|" & fct_ventas_p6[pedido_id]
```

- `COUNTROWS(tabla)` recibe una **tabla**, sin corchetes, y cuenta sus filas en el grupo de cada celda.
- `DISTINCTCOUNT(tabla[columna])` recibe una **columna** y cuenta sus valores distintos en ese grupo.
- `&` une textos, como en Power Query y en Excel. El `"|"` en medio es un separador. Sin él, dos claves distintas podrían quedar iguales al pegarse.
- `pedido_clave` es una **columna calculada**: tiene un valor por fila, como viste en el 243.

## Ejemplo (otros datos)

Una biblioteca con dos sucursales. Cada sucursal numera a sus socios desde `S01`, así que el `S01` de centro y el `S01` de norte son personas distintas. Usa [`244_ej_prestamos_suc.csv`](244_ej_prestamos_suc.csv), en `Unidad 10/`. No se entrega.

```text
prestamo_id,sucursal,socio_id
1,centro,S01
2,centro,S01
3,centro,S02
4,norte,S01
5,norte,S03
```

1. En un informe nuevo, carga el archivo y renombra la tabla a `prestamos`.
2. Crea dos medidas:
   - `Préstamos = COUNTROWS(prestamos)`;
   - `Socios (mal) = DISTINCTCOUNT(prestamos[socio_id])`.
3. Crea una **Tabla** con `sucursal`, `Préstamos` y `Socios (mal)`:

   | sucursal | Préstamos | Socios (mal) |
   | --- | --- | --- |
   | centro | 3 | 2 |
   | norte | 2 | 2 |
   | **Total** | **5** | **3** |

   Las filas suman 4 socios, pero el total dice 3: el total cuenta una sola vez el texto `S01`, aunque son dos personas.
4. Crea la columna calculada `socio_clave = prestamos[sucursal] & "|" & prestamos[socio_id]` y la medida `Socios = DISTINCTCOUNT(prestamos[socio_clave])`. Agrégala a la tabla: centro **2**, norte **2** y total **4**.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu modelo | `Unidad 10/` | `244_conteos_p6.pbix` |
| Consultas de reconciliación, base `northwind` | `Unidad 10/` | `244_consultas.sql` |
| Tus notas | `Unidad 10/` | `244_conteos.md` |

Abre tu `243_medidas_p6.pbix` y guárdalo de inmediato como `244_conteos_p6.pbix`. Trabaja solo en la copia.

**Paso 1. Cuenta con la clave incompleta.**
1. En `fct_ventas_p6`, crea las medidas `Líneas` (con `COUNTROWS`) y `Pedidos (solo pedido_id)` (con `DISTINCTCOUNT` de `pedido_id`).
2. Crea una **Tabla** con `canal` (de `dim_canal_p6`), `Líneas` y `Pedidos (solo pedido_id)`.
3. Anótala en `244_conteos.md`, con la fila del total. ¿Las filas de pedidos suman lo mismo que el total? Explica por qué, nombrando el pedido que causa la diferencia.

**Paso 2. Cuenta con la clave completa.**
1. Crea la columna calculada `pedido_clave` con `origen` y `pedido_id`, y la medida `Pedidos` con `DISTINCTCOUNT` de esa columna.
2. Crea la medida `Ticket promedio = [Ventas] / [Pedidos]`, usando tu medida `Ventas` del 243.
3. Agrega `Pedidos` y `Ticket promedio` a la tabla y anótala completa.

**Paso 3. Reconcilia con SQL.**
1. En `244_consultas.sql`, escribe **dos** consultas sobre `dbt_diego_dev.fct_ventas_p6`:
   - **por canal:** `COUNT(*)`, `COUNT(DISTINCT pedido_id)`, `COUNT(DISTINCT (origen, pedido_id))` y el ticket promedio redondeado a 2 decimales;
   - **total:** las mismas columnas, sin `GROUP BY`.
2. Anota los resultados y compáralos fila por fila con Power BI en `244_conteos.md`.
3. Guarda el informe.

**Criterios de comprobación:**
- `Líneas` = 9 en total;
- `Pedidos (solo pedido_id)` da 6 en total, y `Pedidos` da 7;
- `Ticket promedio`: `sin_canal` 1,000.00, `tienda` 213.33 y `web` 125.67, igual que la Ficha C de tu README; en el total, 288.14;
- cada cifra de Power BI coincide con su consulta SQL, incluido el total.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué `Pedidos (solo pedido_id)` da 1, 3 y 3 por canal, pero 6 en el total?
2. ¿Por qué `pedido_clave` es una columna calculada y `Pedidos` es una medida?
3. Si alguien sumara a mano el ticket promedio de los tres canales, o los promediara, ¿obtendría 288.14? ¿Por qué?

**Lo que repasas:**
- la clave del pedido con su origen (228 y 229);
- columna calculada frente a medida (243);
- promedio ponderado frente a promedio de promedios (231 y 243);
- `COUNT(DISTINCT (origen, pedido_id))` en SQL, la fórmula de tu Ficha C (228 y 229).
