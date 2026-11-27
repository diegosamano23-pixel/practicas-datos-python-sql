# Diseño del almacén — Proyecto 6 (`proyecto_6`)

## Paso 1. Fichas de métrica

### Ficha A: Unidades vendidas por producto y por canal
- **Pregunta:** ¿Cuántas unidades se han vendido por producto y por canal?
- **Fórmula:** `SUM(cantidad)`
- **Incluye:** Pedidos válidos ya procesados en `filas.json` (incluyendo pedidos con `canal = 'sin_canal'` y el lote inicial del `2026-11-11` más lotes posteriores).
- **No incluye:** Registros descartados o no válidos antes de la salida limpia del Proyecto 5, ni unidades anuladas o no entregadas si existieran fuera del lote procesado.
- **Grano:** Una fila por línea de pedido (`origen`, `pedido_id`, `producto_id`), agrupada en el reporte por `producto_id` y `canal`.
- **Denominador:** No aplica (es una métrica aditiva / total).

### Ficha B: Ingreso bruto por día y por categoría
- **Pregunta:** ¿Cuál es el ingreso bruto (`cantidad × precio`) por día y por categoría?
- **Fórmula:** `SUM(cantidad * precio_vigente)`
- **Incluye:** Líneas de pedido con `cantidad` positiva y `precio` vigente del producto en la fecha del pedido (según `valido_desde` / vigencia histórica en el catálogo).
- **No incluye:** Descuentos, impuestos adicionales o devoluciones no reflejadas en `cantidad` y `precio` bruto.
- **Grano:** Una fila por línea de pedido (`origen`, `pedido_id`, `producto_id`), agregada en el reporte por fecha del pedido y `categoria` del producto.
- **Denominador:** No aplica (es una métrica aditiva / total).

### Ficha C: Número de pedidos y ticket promedio por canal
- **Pregunta:** ¿Cuál es el número de pedidos y el ticket promedio por canal?
- **Fórmulas:**
  - **Número de pedidos:** `COUNT(DISTINCT (origen, pedido_id))`. Un pedido se identifica por su fuente y su número, igual que en la clave de los hechos (Paso 2).
  - **Ticket promedio:** `SUM(importe_bruto) / COUNT(DISTINCT (origen, pedido_id))`
- **Incluye:** Todos los pedidos presentes en la tabla de hechos, incluidos los de una sola línea, los de múltiples líneas (como `P101`, que al tener varias filas de productos debe contarse una sola vez como pedido para evitar *fanout*) y los pedidos con `canal = 'sin_canal'`.
- **No incluye:** Contar filas de detalle (`COUNT(*)`) como si cada fila fuera un pedido distinto. El ticket es bruto: no incluye descuentos, impuestos ni envío.
- **Grano:** El hecho está al grano de línea de pedido (`origen`, `pedido_id`, `producto_id`), pero la métrica se evalúa a nivel de **pedido** (`origen`, `pedido_id`) y se reporta por `canal`.
- **Denominador:** `COUNT(DISTINCT (origen, pedido_id))` (número de pedidos únicos en el canal y corte analizado).

---

## Paso 2. Grano y tablas

### 1. Grano y clave de la tabla de hechos
- **Grano:** Una fila por producto dentro de un pedido de una fuente de origen (`origen`, `pedido_id`, `producto_id`).
- **Clave:** `(origen, pedido_id, producto_id)`.
- **¿Basta `pedido_id` + `producto_id` o se necesita `origen`?** No basta `pedido_id` + `producto_id`. Como hay dos fuentes (`origen`) y pueden llegar nuevos lotes, dos fuentes distintas o cargas separadas podrían repetir un mismo `pedido_id` con el mismo `producto_id` (igual que ocurría en el ejemplo con dos sedes numerando préstamos). Incluir `origen` evita colisiones y garantiza unicidad ahora y en lotes futuros.

### 2. Columnas de la tabla de hechos (`fct_ventas`)
- **Claves / dimensiones en el hecho:**
  - `origen` (clave degenerada / de origen, parte de la clave primaria natural y de trazabilidad).
  - `pedido_id` (clave degenerada / identificador del pedido, parte de la clave primaria natural y conteo de pedidos).
  - `producto_id` (clave natural, parte de la clave del grano).
  - `producto_sk` (llave foránea hacia la **versión** de `dim_producto` vigente en la fecha del pedido).
  - `canal` (llave foránea hacia `dim_canal`).
  - `fecha` (`DATE`, llave foránea hacia `dim_fecha`).
- **Medidas y aditividad:**
  - `cantidad` (`INTEGER`): **Aditiva** en todas las dimensiones (`producto`, `canal`, `fecha` y `origen`).
  - `precio_unitario` (`NUMERIC(10, 2)`): **No aditiva** (sumar precios unitarios entre filas no tiene significado analítico). Se guarda el precio aplicado para poder comprobar el importe.
  - `importe_bruto` (`cantidad * precio_unitario`, `NUMERIC(12, 2)`): **Aditiva** en todas las dimensiones (`producto`, `canal`, `fecha` y `origen`).

### 3. Dimensiones
- **`dim_producto`**
  - **Clave:** Clave sustituta `producto_sk`, una por cada versión del producto (con clave natural `producto_id`).
  - **Atributos:** `producto_id`, `nombre`, `categoria`, `precio`, `valido_desde`, `valido_hasta`, `es_actual`.
- **`dim_canal`**
  - **Clave:** `canal` (`TEXT`, clave natural: `web`, `tienda`, `sin_canal`).
  - **Atributos:** `canal` (ej. valor normalizado o `'sin_canal'`).
  - **Decisión sobre `canal = 'sin_canal'`:** Se conserva como un miembro válido explícito en `dim_canal` (en lugar de filtrarlo o dejarlo `NULL`), para que los pedidos sin canal asignado (como `P102`) sigan sumando en unidades e ingresos totales y tengan su propia fila/categoría en los reportes por canal.
- **`dim_fecha`**
  - **Clave:** `fecha` (`DATE`).
  - **Atributos:** `fecha`, `anio`, `mes`, `dia`, `nombre_mes`, `dia_semana`.
- **¿De dónde sale la fecha de cada pedido?** Las filas de `filas.json` no traen una columna de fecha explícita, por lo que la fecha del pedido se toma de la partición/ruta de origen del lote (`fecha=2026-11-11` para este lote, y la fecha correspondiente a cada lote entrante en cargas posteriores como el 12 de noviembre).

---

## Paso 3. Estrella, historia y trazabilidad

### 1. Modelo en estrella (texto)

```text
          dim_producto                              dim_canal
    (producto_sk, producto_id,                       (canal)
     nombre, categoria, precio,                         |
     valido_desde, valido_hasta,                        |
     es_actual)                                         |
               \                                        |
             producto_sk                              canal
                  \                                    /
                   v                                  v
                  +---------------------------------------+
                  |              fct_ventas               |
                  | (origen, pedido_id, producto_id,      |
                  |  producto_sk, canal, fecha, cantidad, |
                  |  precio_unitario, importe_bruto)      |
                  +---------------------------------------+
                                      ^
                                      |
                                    fecha
                                      |
                                  dim_fecha
                          (fecha, anio, mes, dia)
```

### 2. Historia (SCD)

> Sección redactada por el docente a petición de Diego, para su revisión.

| Dimensión | Tipo | Justificación |
| --- | --- | --- |
| `dim_producto` | **SCD tipo 2** | El precio de A1 cambia de 35.00 a 40.00 el 12 de noviembre. El ingreso de cada pedido debe usar el precio vigente en su fecha. Con tipo 1, al sobrescribir el precio, las ventas del 11 de noviembre se recalcularían con 40.00 y el ingreso histórico cambiaría sin que haya cambiado ninguna venta. |
| `dim_canal` | Tipo 1 | Solo tiene el nombre del canal. Si se corrige un nombre, los reportes pasados deben mostrar el nombre corregido. |
| `dim_fecha` | Sin cambios | Es un calendario fijo; una fecha no cambia de atributos. |

**Vigencias de `dim_producto`:**
- `valido_desde` viene del catálogo.
- `valido_hasta` se calcula como el siguiente `valido_desde` del mismo producto, o `9999-12-31` si no hay otra versión (213A).
- `es_actual` es verdadero cuando `valido_hasta = 9999-12-31`.

**Vínculo temporal:** cada línea de pedido se une con la versión de su producto que cumple `fecha >= valido_desde AND fecha < valido_hasta` (213B). Debe encontrar exactamente una versión.

### 3. Trazabilidad

> Sección redactada por el docente a petición de Diego, para su revisión.

| Tabla.columna | Archivo de origen | Campo de origen | Regla aplicada |
| --- | --- | --- | --- |
| `fct_ventas.origen` | `filas.json` | `origen` | Sin cambio |
| `fct_ventas.pedido_id` | `filas.json` | `pedido_id` | Sin cambio |
| `fct_ventas.producto_id` | `filas.json` | `producto_id` | Sin cambio |
| `fct_ventas.canal` | `filas.json` | `canal` | Sin cambio; `sin_canal` ya viene asignado por el Proyecto 5 |
| `fct_ventas.fecha` | Ruta del lote | `fecha=2026-11-11` | Texto de la partición a `DATE` |
| `fct_ventas.cantidad` | `filas.json` | `cantidad` | Sin cambio (ya es entero) |
| `fct_ventas.producto_sk` | `dim_producto` | `producto_sk` | Versión vigente en la fecha del pedido |
| `fct_ventas.precio_unitario` | `catalogo_productos.csv` (vía `dim_producto`) | `precio` | Precio vigente en la fecha del pedido; texto a `NUMERIC(10, 2)` |
| `fct_ventas.importe_bruto` | Calculada | `cantidad`, `precio` | `cantidad * precio_unitario` |
| `dim_producto.producto_sk` | Generada | — | Una clave por versión de producto |
| `dim_producto.producto_id` | `catalogo_productos.csv` | `producto_id` | Sin cambio |
| `dim_producto.nombre` | `catalogo_productos.csv` | `nombre` | Sin cambio |
| `dim_producto.categoria` | `catalogo_productos.csv` | `categoria` | Sin cambio |
| `dim_producto.precio` | `catalogo_productos.csv` | `precio` | Texto a `NUMERIC(10, 2)` |
| `dim_producto.valido_desde` | `catalogo_productos.csv` | `valido_desde` | Texto a `DATE` |
| `dim_producto.valido_hasta` | Calculada | `valido_desde` | Siguiente `valido_desde` del mismo producto o `9999-12-31` |
| `dim_producto.es_actual` | Calculada | `valido_hasta` | `valido_hasta = 9999-12-31` |
| `dim_canal.canal` | `filas.json` | `canal` | Valores distintos |
| `dim_fecha.*` | Generada | — | Calendario con `generate_series` (209) |

---

## Notas de revisión del docente (25 de noviembre de 2026)

Cambios hechos a petición de Diego, para que los revise:

1. **Título:** se quitó `lab_228`; ese esquema no existe en este proyecto.
2. **Ficha C:** los pedidos se cuentan con `COUNT(DISTINCT (origen, pedido_id))`, sin la alternativa con `pedido_id` solo. Así coincide con la clave elegida en el Paso 2.
3. **Paso 2.2 y dimensiones:** se eligió una sola opción donde había dos.
   - `producto_sk` apunta a la versión del producto.
   - `canal` y `fecha` son claves naturales.
   - `cantidad` es `INTEGER`.
   - Se añadió `producto_id` al hecho porque forma parte de la clave del grano.
4. **Estrella:** se ajustó a esas claves y se cerró el bloque de código, que había quedado abierto.
5. **Pasos 3.2 y 3.3:** faltaban en el archivo y los redactó el docente. Están marcados como tales.
