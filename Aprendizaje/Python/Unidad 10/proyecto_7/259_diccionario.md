# Diccionario de datos — Papelería Tres Puntos

## Grano y llaves

* **Grano de `ventas`:** Cada fila representa una **línea o renglón de detalle dentro de un ticket de venta** (una combinación de ticket, línea, fecha, sucursal, canal y producto vendida en cierta cantidad a un precio unitario).
* **Llaves de `ventas`:**
  * **Llave primaria / natural compuesta:** `ticket_id` + `linea` (identifica de forma única cada renglón dentro de un ticket; comprobado: 0 duplicados en 13,619 filas).
  * **Llaves foráneas hacia dimensiones:** `fecha` (hacia `calendario.csv`), `sucursal_id` (hacia `sucursales.csv`) y `producto_id` (hacia `productos.csv`).
* **Llaves de las dimensiones (lado uno de cada relación):** `productos[producto_id]`, `sucursales[sucursal_id]` y `calendario[fecha]`.

---

## Tablas de `datos/`

Los tipos son los que se asignan en Power Query (paso 1 del 257): fechas como **Fecha**; `ticket_id`, `linea`, `cantidad`, `precio_unitario`, `precio_lista`, `costo_unitario`, `anio` y `mes_num` como **Número entero**; lo demás como **Texto**.

### `ventas.csv`

| Columna | Tipo | Significado | Ejemplo |
| :--- | :--- | :--- | :--- |
| `ticket_id` | Número entero | Identificador del ticket de venta | `100691` |
| `linea` | Número entero | Número de renglón o partida dentro del mismo ticket | `1` |
| `fecha` | Fecha | Fecha en que se registró la venta | `2026-01-05` |
| `sucursal_id` | Texto | Clave de la sucursal donde ocurrió la venta | `S1` |
| `canal` | Texto | Canal de venta (`Mostrador` o `En línea`) | `Mostrador` |
| `producto_id` | Texto | Clave del producto o servicio vendido | `P16` |
| `cantidad` | Número entero | Unidades vendidas en el renglón | `5` |
| `precio_unitario` | Número entero | Precio unitario de venta aplicado en el renglón ($) | `35` |

### `productos.csv`

| Columna | Tipo | Significado | Ejemplo |
| :--- | :--- | :--- | :--- |
| `producto_id` | Texto | Identificador único del producto o servicio | `P01` |
| `producto` | Texto | Nombre descriptivo del artículo o servicio | `Cuaderno profesional` |
| `categoria` | Texto | Categoría comercial del producto (`Escolar`, `Oficina`, `Arte`, `Servicios`) | `Escolar` |
| `precio_lista` | Número entero | Precio de lista de referencia del catálogo ($) | `45` |
| `costo_unitario` | Número entero | Costo unitario de catálogo del producto ($) | `27` |

### `sucursales.csv`

| Columna | Tipo | Significado | Ejemplo |
| :--- | :--- | :--- | :--- |
| `sucursal_id` | Texto | Identificador único de la sucursal | `S1` |
| `sucursal` | Texto | Nombre de la sucursal | `Centro` |
| `fecha_apertura` | Fecha | Fecha de apertura de la sucursal | `2019-03-01` |

### `calendario.csv`

| Columna | Tipo | Significado | Ejemplo |
| :--- | :--- | :--- | :--- |
| `fecha` | Fecha | Fecha diaria del calendario (llave hacia `ventas[fecha]`); tabla marcada como tabla de fechas | `2025-12-01` |
| `anio` | Número entero | Año calendario | `2025` |
| `mes_num` | Número entero | Número de mes (`1` a `12`) | `12` |
| `anio_mes` | Texto (`YYYY-MM`) | Año y mes concatenado para agrupaciones y filtros mensuales | `2025-12` |

---

## Medidas

Fórmulas tomadas de las fichas del 256, que el 257 pidió implementar tal cual, y de lo que Diego declaró en el 257 (`PREVIOUSMONTH`). Los formatos son los que se ven en las capturas del 259. El modelo del `.pbix` no se puede leer fuera de Power BI: cada fórmula se confirma en el panel **Datos**, dando clic en la medida y leyendo la barra de fórmulas.

| Medida | Fórmula DAX | Formato en el tablero | Valor de control (año) | Origen |
| :--- | :--- | :--- | :--- | :--- |
| `Ventas` | `SUMX(ventas, ventas[cantidad] * ventas[precio_unitario])` | Número entero, sin separador (`2514459`) | `2,514,459` | Ficha 1 (256) |
| `Margen bruto` | `[Ventas] - SUMX(ventas, ventas[cantidad] * RELATED(productos[costo_unitario]))` | Moneda entera (`$969,706`) | `969,706` | Ficha 5 (256) |
| `Margen bruto %` | `DIVIDE([Ventas] - SUMX(ventas, ventas[cantidad] * RELATED(productos[costo_unitario])), [Ventas])` | Porcentaje con 2 decimales (`38.57%`) | `38.57 %` | Ficha 2 (256) |
| `Tickets` | `DISTINCTCOUNT(ventas[ticket_id])` | Número entero (`7380`) | `7,380` | Medida de apoyo (257) |
| `Ticket promedio` | `DIVIDE([Ventas], DISTINCTCOUNT(ventas[ticket_id]))` | Decimal con 2 decimales (`340.71`) | `340.71` | Ficha 3 (256) |
| `Participación en línea %` | `DIVIDE(CALCULATE([Ventas], ventas[canal] = "En línea"), [Ventas])` | Porcentaje con 2 decimales (`17.20%`) | `17.20 %` (ventas en línea 432,466) | Ficha 4 (256) |
| `Datos hasta` | `MAX(ventas[fecha])` | Fecha `aaaa-mm-dd` (`2026-11-30`) | `2026-11-30` | Fecha de corte (254 y 256) |
| `Ventas mes anterior` | `CALCULATE([Ventas], PREVIOUSMONTH(calendario[fecha]))` | Número entero | En blanco sin mes; `214,429` con `Mes = 2026-11` | Medida de apoyo (257) |
| `Var. % mes anterior` | `DIVIDE([Ventas] - [Ventas mes anterior], [Ventas mes anterior])` | Porcentaje con 2 decimales (`2.67%`) | En blanco sin mes; `2.67 %` con `Mes = 2026-11` | Medida de apoyo (257) |

**Margen por canal (solicitud de cambio del 259):** no se crearon medidas nuevas. La tabla del tablero usa `Margen bruto` y `Margen bruto %` con la columna `ventas[canal]`. Valores de control:

| Canal | Año | Noviembre 2026 |
| :--- | :--- | :--- |
| En línea | 163,839 (37.88 %) | 17,093 (38.81 %) |
| Mostrador | 805,867 (38.71 %) | 66,194 (37.58 %) |
| Total | 969,706 (38.57 %) | 83,287 (37.83 %) |

---

Nota de autoría (2026-12-03): Diego pidió que el docente terminara las correcciones. El docente quitó las marcas `[cite: …]`, unificó los tipos, agregó las llaves de las dimensiones y la medida `Datos hasta`, y corrigió `Ventas mes anterior` (`PREVIOUSMONTH`) y el valor de las ventas en línea (432,466). También quitó las medidas por canal que no existen en el modelo, igual que `Costo total` y `Ventas en línea`, que no aparecen como medidas aparte en las fichas. Por último, agregó la columna Origen y la tabla de control por canal. El resto de las descripciones es de Diego.
