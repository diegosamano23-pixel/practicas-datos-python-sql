## Solicitud de cambio

> «Me gustó mucho. Antes de la junta agrégame dos cosas: quiero ver si la venta en línea nos deja el mismo margen que el mostrador, y quiero el margen ya descontando lo que nos cuestan los envíos.»

### Clasificación

* **Margen bruto % por canal (`En línea` vs. `Mostrador`):** **Sí.** `ventas.csv` tiene `canal`, `cantidad` y `precio_unitario` (para calcular las ventas), y `productos.csv` tiene `producto_id` y `costo_unitario` (para calcular el costo total y el margen bruto).
* **Margen descontando lo que cuestan los envíos:** **No.** Ninguno de los archivos en `datos/` (`ventas.csv`, `productos.csv`, `sucursales.csv` y `calendario.csv`) tiene columnas de costo de envío, flete, tarifa de paquetería ni envío absorbido por pedido o línea.

### Análisis de impacto

| Elemento | ¿Cambia? | Qué cambia |
| :--- | :--- | :--- |
| Fichas | No (se amplía su uso) | No se crea ficha nueva: las fichas 2 y 5 (`Margen bruto %` y `Margen bruto`) se aplican también por canal (`En línea` vs. `Mostrador`); las fichas existentes quedan intactas. |
| Medidas | No (se reutilizan) | Se reutilizan las medidas ya existentes (`Margen bruto` y `Margen bruto %`) con la columna `ventas[canal]`; no se crea medida de margen neto de envío por falta de datos. |
| Visuales | Sí | Tabla nueva (`canal`, `Margen bruto`, `Margen bruto %`) en la parte superior de la página principal (`Resumen Ejecutivo`), junto a los filtros de `AÑO Y MES`, `SUCURSAL`, `CANAL` y `CATEGORIA`. Los demás visuales no cambian. |
| Interacciones y segmentaciones | No (se comprueba) | Se mantiene el comportamiento de segmentadores y resaltado cruzado; se verifica que sin filtros el `Margen bruto %` total siga en `38.57%`. |
| Control | Sí | Se agrega en `259_control.py` el cálculo de `Margen bruto` y `Margen bruto %` por canal para el año completo y para `2026-11`, además de comprobar `38.57%` sin filtros. |
| Hallazgos | No | `258_hallazgos.md` no se modifica. La comparación de margen entre `En línea` (37.88 %) y `Mostrador` (38.71 %) queda documentada en este archivo y en el README, sin atribuir causas. |
| README | Sí | Se documenta el cambio de requisito, qué quedó incluido y qué quedó fuera de alcance por falta de datos de envíos. |

### Decisión de diseño en el tablero

* Coloco una tabla pequeña de `Margen bruto` y `Margen bruto %` por canal en la parte superior de la misma página **Resumen Ejecutivo** (sin añadir páginas nuevas ni más clics, petición 6), para que Laura vea de inmediato la comparación junto con los filtros actuales.

### Comprobación de control (`259_control.py` vs. Power BI)

| Medida | Filtro | Power BI | Control | ¿Coincide? |
| :--- | :--- | :--- | :--- | :--- |
| `Margen bruto %` | Sin filtros (Año completo) | `38.57%` | `38.57%` | Sí |
| `Margen bruto` / `Margen bruto %` | Año — Canal: `En línea` | `37.88%` | `$163,839.00` (`37.88%`) | Sí |
| `Margen bruto` / `Margen bruto %` | Año — Canal: `Mostrador` | `38.71%` | `$805,867.00` (`38.71%`) | Sí |
| `Margen bruto` / `Margen bruto %` | `2026-11` — Canal: `En línea` | `38.81%` | `$17,093.00` (`38.81%`) | Sí |
| `Margen bruto` / `Margen bruto %` | `2026-11` — Canal: `Mostrador` | `37.58%` | `$66,194.00` (`37.58%`) | Sí |

### Nota para Laura sobre el margen descontando envíos

Hola Laura: revisamos la solicitud de descontar el costo de envío y no podemos calcularlo con los datos actuales porque en `datos/` no existe información del costo de envío por ticket, línea o pedido (tampoco hay un costo estimado oficial registrado en el proyecto). Inventar un costo de envío promedio daría un margen engañoso. Lo que te propongo es agregar el campo de costo real de envío (o tarifa de paquetería/flete por envío o pedido) en el origen de datos para poder calcular el margen neto real con respaldo.


---

Nota de autoría (2026-12-03): a petición de Diego, el docente corrigió las filas Fichas, Medidas, Visuales y Hallazgos del análisis de impacto y la decisión de diseño, para que coincidan con el tablero (tabla nueva por canal, sin medidas nuevas) y con `258_hallazgos.md`, que no cambió. El resto es de Diego.
