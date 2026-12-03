# Ejercicio 233: Hoja de cálculo: tablas y tipos

## Paso 1. Encabezados y conteo de líneas

| Columna | Tipo que debería tener | Por qué |
| --- | --- | --- |
| `folio` | Texto | Es un identificador alfanumérico (`F-001`, `F-002`, etc.) y no se opera matemáticamente. |
| `fecha` | Fecha | Representa el día de la venta; en Excel es un número de serie con formato de fecha para ordenar y filtrar por tiempo. |
| `sucursal` | Texto | Es una etiqueta de categoría (`centro`, `norte`), no una cantidad numérica. |
| `producto_id` | Texto | Es un código/clave de producto que conserva ceros a la izquierda (`0101`, `0204`, `0310`, `0412`). |
| `producto` | Texto | Es el nombre descriptivo del artículo (`Cuaderno`, `Pluma`, `Calculadora`, `Mochila`). |
| `cantidad` | Número | Es una medida aditiva de unidades vendidas que se debe sumar. |
| `precio_unitario` | Número | Es el precio de cada unidad y permite calcular o revisar importes. |
| `importe` | Número | Es el monto monetario de cada línea (`cantidad * precio_unitario`) y se suma en los reportes. |

- **Conteo con `CONTARA`:** `10` líneas (`A2:A11`), lo cual **sí coincide** con las `10` líneas reportadas por la caja.

---

## Paso 2. Celdas con el tipo equivocado y cifras antes de corregir

- **Celdas con tipo equivocado (alineadas a la izquierda / con marca de texto):**
  - En `cantidad`: `F5` (`'3'`).
  - En `importe`: `H7` (`'24.00'`) y `H8` (`'180.00'`).
  - En `fecha`: `B8` (`'2026-12-03'`) y `B9` (`'2026-12-03'`) están guardadas como texto, mientras `B2:B7` y `B10:B11` son fechas reales.
  - *(Nota: `D2:D11` en `producto_id` están guardadas como texto, lo cual es correcto para conservar sus ceros a la izquierda).*

- **Comparación antes de corregir vs. totales de la caja:**
  - `SUMA` de `cantidad`: `17` (contra `20` de la caja; faltan `3` unidades de `F5`).
  - `CONTAR` de `cantidad`: `9` celdas numéricas de `10` líneas.
  - `SUMA` de `importe`: `806.00` (contra `1,010.00` de la caja; faltan `204.00` de `H7` = `24.00` y `H8` = `180.00`).
  - `CONTAR` de `importe`: `8` celdas numéricas de `10` líneas.

---

## Paso 3. Corrección y comprobación

- **Método usado:** Se utilizó ESNUMERO para comprobar fecha, cantidad  e importe. Para convertir los valores a números se utilizó "VALOR" - en fecha se combinó con un formato de fecha corta para mostrar la fecha. Hice la corrección en una tabla aparte (`A14:H24`) con fórmulas, en lugar de cambiar las celdas originales de la tabla inicial, validando después con columnas auxiliares de `ESNUMERO` y los totales de control.

- **Cifras después de corregir:**
  - `Lineas con CONTARA`: `10`.
  - `SUMA` de `cantidad`: `20` (coincide con la caja).
  - `SUMA` de `importe`: `1010.00` (coincide con la caja).
  - `producto_id` se conserva como texto (`0101`, `0204`, `0310`, `0412`) y `233_caja_papeleria.xlsx` queda sin cambios.