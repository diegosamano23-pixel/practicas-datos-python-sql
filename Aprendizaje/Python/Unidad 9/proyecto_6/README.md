# Proyecto 6: almacén de ventas con dbt y PostgreSQL

Proyecto personal de práctica (Unidad 9). Convierte los lotes de pedidos que deja limpios el pipeline del Proyecto 5 en un **modelo en estrella**: una tabla de hechos de ventas y tres dimensiones. El almacén conserva el historial de precios, se carga de forma incremental y se valida con pruebas automáticas y una conciliación contra la fuente.

> **Autoría de este README:** lo redactó el docente a petición de Diego, a partir del código, los registros de ejecución y el diseño del proyecto. Diego lo verifica reproduciendo los pasos de «Cómo ejecutarlo».

## Problema

El almacén responde tres preguntas, definidas en las fichas de métrica de [`228_diseno.md`](228_diseno.md):

| Ficha | Pregunta | Fórmula |
| --- | --- | --- |
| A | ¿Cuántas unidades se venden por producto y por canal? | `SUM(cantidad)` |
| B | ¿Cuál es el ingreso bruto por día y por categoría? | `SUM(cantidad * precio vigente)` |
| C | ¿Cuántos pedidos hay y cuál es el ticket promedio por canal? | `COUNT(DISTINCT (origen, pedido_id))` y `SUM(importe_bruto) / pedidos` |

## Datos de entrada

| Archivo | Contenido |
| --- | --- |
| `datos/procesado/fecha=AAAA-MM-DD/filas.json` | Un lote de líneas de pedido por día, con `origen`, `pedido_id`, `canal`, `producto_id` y `cantidad`. La fecha del pedido se toma del nombre de la carpeta. |
| `datos/catalogo_productos.csv` | Catálogo de productos con `precio` y `valido_desde`. Un producto puede tener varias versiones de precio. |

Lotes incluidos:

| Lote | Filas | Unidades | Procedencia |
| --- | --- | --- | --- |
| `fecha=2026-11-11` | 5 | 11 | Copia de la salida del Proyecto 5 |
| `fecha=2026-11-12` | 4 | 9 | Preparado por el docente para practicar la carga incremental |

Los datos son ficticios.

## Estructura

```text
Unidad 9/
├── .venv_dbt/                  entorno de Python con dbt
├── proyecto_6/                 este proyecto
│   ├── datos/                  fuentes (lotes JSON y catálogo)
│   ├── exportar_lote_229.py    junta todos los lotes en el seed de pedidos
│   ├── conciliar_fuente_230.py calcula los totales de control desde los JSON
│   ├── 228_diseno.md           fichas, grano, estrella, historia y trazabilidad
│   └── 229_consultas_pgadmin.sql  consultas de comprobación y resultados anotados
└── ventas_analiticas/          proyecto dbt
    ├── seeds/                  p6_pedidos.csv, p6_catalogo_productos.csv, p6_control_fuente.csv
    ├── models/proyecto_6/      modelos y p6_pruebas.yml
    └── tests/                  pruebas singulares p6_*.sql
```

## Cómo ejecutarlo

**Requisitos:**
- PostgreSQL con una base disponible para el almacén.
- El entorno `Unidad 9/.venv_dbt` con `dbt-core` y `dbt-postgres` instalados. Este proyecto se ejecutó con dbt 1.13.0-b1 y el adaptador postgres 1.11.0.
- Un **perfil de dbt** llamado `ventas_analiticas` en `~/.dbt/profiles.yml`, con el host, la base, el esquema y el usuario de tu PostgreSQL. El perfil contiene credenciales: **no forma parte del repositorio** y cada persona configura el suyo.
- Python 3 para los dos scripts, que solo usan la biblioteca estándar.

**Comandos**, en este orden, desde la carpeta `Unidad 9/ventas_analiticas` en PowerShell:

```powershell
py ..\proyecto_6\exportar_lote_229.py
py ..\proyecto_6\conciliar_fuente_230.py
..\.venv_dbt\Scripts\dbt.exe build --select +path:models/proyecto_6 p6_control_fuente --full-refresh
```

Si `py` no está disponible, se puede usar `python`.

1. `exportar_lote_229.py` busca **todas** las carpetas `fecha=*`, agrega la fecha del lote a cada fila y escribe `seeds/p6_pedidos.csv`. Imprime las filas de cada lote: 5 y 4.
2. `conciliar_fuente_230.py` lee los mismos JSON y escribe `seeds/p6_control_fuente.csv`, con filas y unidades por fecha y origen.
3. `dbt build` carga los tres seeds, construye los seis modelos y ejecuta las 13 pruebas en el orden del linaje.
   - Con `--full-refresh`, la tabla de hechos se reconstruye desde cero.
   - Sin esa opción, la ejecución es incremental.

**Resultado esperado:** `PASS=22 WARN=0 ERROR=0 SKIP=0 TOTAL=22`, y `fct_ventas_p6` con `SELECT 9`.

En una ejecución diaria se omite `--full-refresh`. La tabla de hechos solo reprocesa desde la fecha más reciente ya cargada.

## Modelo

```text
dim_producto_p6 ──producto_sk──┐
dim_canal_p6 ─────canal────────┼──► fct_ventas_p6
dim_fecha_p6 ─────fecha────────┘
```

| Modelo | Tipo | Contenido |
| --- | --- | --- |
| `stg_p6_pedidos` | vista | Pedidos del seed; `fecha_lote` pasa a llamarse `fecha` |
| `stg_p6_catalogo` | vista | Catálogo del seed |
| `dim_producto_p6` | tabla | Una fila por **versión** de producto: `producto_sk`, `nombre`, `categoria`, `precio`, `valido_desde`, `valido_hasta`, `es_actual` |
| `dim_canal_p6` | tabla | Canales distintos: `web`, `tienda` y `sin_canal` |
| `dim_fecha_p6` | tabla | Calendario de noviembre de 2026 con `anio`, `mes`, `dia` y `dia_semana` |
| `fct_ventas_p6` | incremental | Una fila por línea de pedido, con `cantidad`, `precio_unitario` e `importe_bruto` |

**Grano de la tabla de hechos:** una fila por producto dentro de un pedido de una fuente. La clave es `(origen, pedido_id, producto_id)`.

**Medidas:**
- `cantidad` e `importe_bruto` son aditivas.
- `precio_unitario` no es aditiva. Se guarda para poder comprobar el importe.

**Historia de precios (SCD tipo 2):** cada cambio de precio crea una versión nueva en `dim_producto_p6`.
- `valido_hasta` es el siguiente `valido_desde` del mismo producto, o `9999-12-31` si no hay otro.
- Cada venta se une con la versión vigente en su fecha: `fecha >= valido_desde AND fecha < valido_hasta`.
- Ejemplo: A1 cuesta 35.00 el 2026-11-11 y 40.00 desde el 2026-11-12.

## Decisiones

- **La clave del pedido incluye `origen`.** Cada fuente numera sus pedidos, y `P101` existe en `api_pedidos` y en `archivo_sucursal`. Contando solo `pedido_id` saldrían 6 pedidos en lugar de 7.
- **El hecho guarda `producto_sk` y las consultas unen por esa clave.** Si se uniera por `producto_id`, cada venta de A1 se multiplicaría por sus dos versiones (*fanout*). Por ejemplo, Papelería del 2026-11-11 pasaría de 105.00 a 210.00.
- **`sin_canal` es un miembro válido de `dim_canal_p6`.** Así los pedidos sin canal siguen sumando en los totales y tienen su propia fila en los reportes.
- **El hecho es incremental**, con `unique_key = ['origen', 'pedido_id', 'producto_id']` y la estrategia `delete+insert`.
  - Cada ejecución reprocesa desde la fecha máxima ya cargada (`>=`). Si un lote se corrige, se reemplazan sus filas y no se duplican.
  - Al cargar el lote del 12, la ejecución procesó 4 filas. La reconstrucción completa dio el mismo resultado: 9 filas, 20 unidades y 2017.00.
- **Los lotes se descubren con `Path.glob("fecha=*/filas.json")` y se ordenan con `sorted()`.** Un lote nuevo se carga sin editar el código.

## Simplificaciones y limitaciones

- Los pedidos entran como **seed** que genera un script, no desde una base de origen ni una fuente declarada en dbt. El seed se reescribe completo en cada ejecución; solo la tabla de hechos es incremental.
- `seeds/p6_catalogo_productos.csv` es una copia sin cambios de `datos/catalogo_productos.csv`. Si el catálogo cambia, hay que volver a copiarlo.
- El lote del **2026-11-12 lo preparó el docente**, con dos casos a propósito: el cambio de precio de A1 y un `P101` repetido en otra fuente.
- `dim_fecha_p6` cubre **solo noviembre de 2026** y no incluye `nombre_mes`, aunque el diseño del 228 lo menciona.
- La ventana incremental empieza en la fecha máxima cargada. Un lote **atrasado**, con fecha anterior a esa, no entraría sin un `--full-refresh`.
- `p6_control_fuente.csv` debe regenerarse con su script antes de cada `dbt build`. Si no, se compara contra totales viejos.
- Se usó una versión beta de dbt (1.13.0-b1). Para un uso estable conviene fijar una versión estable.
- En `228_diseno.md`, las secciones **3.2 (Historia)** y **3.3 (Trazabilidad)** las redactó el docente a petición de Diego y están marcadas como tales.

## Pruebas y resultados

| Prueba | Tipo | Qué revisa |
| --- | --- | --- |
| `unique` y `not_null` en `dim_producto_p6.producto_sk`, `dim_canal_p6.canal` y `dim_fecha_p6.fecha` | incluidas | Cada dimensión tiene una clave única y sin nulos (6 pruebas) |
| `not_null` en `fct_ventas_p6.producto_sk` | incluida | Cada venta encontró una versión de producto |
| `relationships` de `fct_ventas_p6` hacia las tres dimensiones | incluidas | Toda clave del hecho existe en su dimensión (3 pruebas) |
| `p6_grano_unico` | singular | Ninguna combinación `(origen, pedido_id, producto_id)` se repite |
| `p6_vigencias_sin_traslape` | singular | Ningún producto tiene dos versiones vigentes al mismo tiempo |
| `p6_conciliacion_fuente` | singular | Filas y unidades por fecha y origen coinciden con los JSON originales (`FULL OUTER JOIN`) |

`dbt build` ejecuta las pruebas junto con los modelos. Si una prueba de una dimensión falla, la tabla de hechos que depende de ella queda en `SKIP` y no se construye con datos defectuosos.

**Comprobaciones realizadas:**
- Ejecución completa: `PASS=22` (3 seeds, 6 modelos y 13 pruebas).
- Al cambiar a propósito un total de control, `p6_conciliacion_fuente` dio `FAIL 1`. Se restauró volviendo a ejecutar el script.
- Las consultas y sus resultados están anotados en [`229_consultas_pgadmin.sql`](229_consultas_pgadmin.sql).

**Cifras finales:** 9 filas, 0 `producto_sk` nulos, 20 unidades e ingreso bruto de 2017.00.

Ficha A, unidades por producto y canal:

| producto | canal | unidades |
| --- | --- | --- |
| A1 | tienda | 1 |
| A1 | web | 5 |
| B2 | tienda | 5 |
| B2 | web | 1 |
| C3 | sin_canal | 4 |
| C4 | tienda | 3 |
| C4 | web | 1 |

Ficha B, ingreso bruto por día y categoría:

| fecha | categoría | ingreso bruto |
| --- | --- | --- |
| 2026-11-11 | Electrónica | 540.00 |
| 2026-11-11 | Escritura | 12.00 |
| 2026-11-11 | Mochilas | 1000.00 |
| 2026-11-11 | Papelería | 105.00 |
| 2026-11-12 | Electrónica | 180.00 |
| 2026-11-12 | Escritura | 60.00 |
| 2026-11-12 | Papelería | 120.00 |

Ficha C, pedidos y ticket promedio por canal:

| canal | ingreso | pedidos | ticket |
| --- | --- | --- | --- |
| sin_canal | 1000.00 | 1 | 1000.00 |
| tienda | 640.00 | 3 | 213.33 |
| web | 377.00 | 3 | 125.67 |
