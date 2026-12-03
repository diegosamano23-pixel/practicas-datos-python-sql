# Ejercicio 233. Hoja de cálculo: tablas y tipos

Antes de llegar a Power BI, mucha información del negocio pasa por Excel: exportaciones de la caja, listas de precios, reportes que alguien arma a mano. Este ejercicio revisa la primera trampa de esas hojas, **el tipo de dato de cada celda**.

## La idea (una sola)

En Excel, una celda que **se ve** como número puede estar guardada como **texto**. Excel no da error: simplemente la **ignora** al sumar.

| Tipo | Ejemplo | Cómo se reconoce (alineación General) |
| --- | --- | --- |
| Texto | `F-001`, `centro`, `0101` | Se alinea a la izquierda |
| Número | `40.00`, `3` | Se alinea a la derecha |
| Fecha | `2026-12-03` | Se alinea a la derecha. Por dentro es un **número**: los días desde 1900 |

Si un número está guardado como texto, también se alinea a la izquierda y suele mostrar un **triángulo verde** en la esquina.

**Por qué importa en equipos reales:** un total que «se ve bien» pero dejó fuera dos celdas de texto llega tal cual al reporte. Por eso antes de sumar se revisa el tipo de cada columna. En pandas y en SQL pasa lo mismo cuando una columna de números llega como texto.

**Términos nuevos:**
- **Tipo de dato:** la clase de valor que guarda una celda (texto, número o fecha). Decide qué operaciones se pueden hacer con ella.
- **Número almacenado como texto:** una celda que parece número pero Excel trata como texto. `SUMA` la ignora.
- **Número de serie de fecha:** la forma en que Excel guarda una fecha, como un número de días. Por eso se pueden restar dos fechas.

## Funciones nuevas

Todas vienen en Excel; no hay nada que instalar. Si tu Excel está en inglés, usa el nombre de la derecha.

| Función | Qué recibe | Qué devuelve | En inglés |
| --- | --- | --- | --- |
| `=ESNUMERO(A2)` | Una celda | `VERDADERO` si es número **o fecha** | `ISNUMBER` |
| `=ESTEXTO(A2)` | Una celda | `VERDADERO` si es texto | `ISTEXT` |
| `=CONTAR(A2:A10)` | Un rango | Cuántas celdas tienen **número** | `COUNT` |
| `=CONTARA(A2:A10)` | Un rango | Cuántas celdas **no están vacías** | `COUNTA` |
| `=VALOR(A2)` | Un texto que parece número | El número | `VALUE` |
| `=FECHANUMERO(A2)` | Un texto que parece fecha | El número de serie de esa fecha | `DATEVALUE` |

## Ejemplo (otros datos)

Abre un libro **nuevo y vacío** de Excel y escribe esto tal cual. El apóstrofo `'` obliga a Excel a guardar el valor como texto; no se ve en la celda.

| Celda | Escribe | Celda | Escribe |
| --- | --- | --- | --- |
| A1 | `multa` | C1 | `fecha` |
| A2 | `10` | C2 | `2026-12-03` |
| A3 | `'20` | C3 | `'2026-12-04` |
| A4 | `30` | | |

Después escribe estas fórmulas en la columna E:

| Celda | Fórmula | Resultado | Por qué |
| --- | --- | --- | --- |
| E1 | `=SUMA(A2:A4)` | `40` | `SUMA` ignora el `'20` porque es texto |
| E2 | `=CONTAR(A2:A4)` | `2` | Solo cuenta números |
| E3 | `=CONTARA(A2:A4)` | `3` | Cuenta todo lo que no está vacío |
| E4 | `=ESTEXTO(A3)` | `VERDADERO` | El `'20` es texto |
| E5 | `=VALOR(A3)` | `20` | Lo convierte en número |
| E6 | `=ESNUMERO(C2)` | `VERDADERO` | Una fecha es un número por dentro |
| E7 | `=ESNUMERO(C3)` | `FALSO` | Esa «fecha» es texto |
| E8 | `=FECHANUMERO(C3)` | `46360` | El número de serie del 2026-12-04 |

Para ver el número de serie de C2, cambia su formato a **General** (Inicio > Número). Verás `46359`. Para que E8 se vea como fecha, cámbialo a formato de fecha.

Si `CONTAR` y `CONTARA` no coinciden en una columna de números, hay celdas que no son número.

Este libro de ejemplo no se entrega.

## Tu práctica (3 pasos)

La gerente de la papelería recibió de la caja la exportación de la primera semana de diciembre. **La caja reporta:**

| Totales de control | Valor |
| --- | --- |
| Líneas | 10 |
| Unidades (`cantidad`) | 20 |
| Importe | 1,010.00 |

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Exportación de la caja (preparada por el docente, **no se modifica**) | `Unidad 10/` | `233_caja_papeleria.xlsx` |
| Tu copia revisada | `Unidad 10/` | `233_caja_revisada.xlsx` |
| Tus hallazgos | `Unidad 10/` | `233_tipos.md` |

**Paso 1. Revisa los encabezados.**
1. Abre `233_caja_papeleria.xlsx` y guárdalo de inmediato como `233_caja_revisada.xlsx` (Archivo > Guardar como). Trabaja solo en la copia.
2. En `233_tipos.md`, escribe una tabla con cada columna, el **tipo que debería tener** (texto, número o fecha) y una frase de por qué.
3. Cuenta las líneas con `CONTARA` y anota si coincide con la caja.

**Paso 2. Encuentra las celdas con el tipo equivocado.**
1. En la copia, agrega columnas auxiliares a la derecha de la tabla, con `ESNUMERO`, para `fecha`, `cantidad` e `importe`.
2. En `233_tipos.md`, anota:
   - qué celdas tienen el tipo equivocado (por ejemplo, `B5`);
   - `SUMA` de `cantidad`, `SUMA` de `importe` y `CONTAR` de `importe`, **antes de corregir**, comparados con los totales de la caja.

**Paso 3. Corrige y comprueba.**
1. Convierte esas celdas en la copia. Puedes usar `VALOR`, `FECHANUMERO` o la opción «Convertir en número» del triángulo verde.
   - Si usas una fórmula en una columna auxiliar, copia el resultado y pégalo sobre la celda original con **Pegar valores**. Si no, la celda seguiría dependiendo de la fórmula.
   - Si una fórmula da `#¡VALOR!`, anótalo y avísame.
2. Comprueba que tus columnas auxiliares den `VERDADERO` en todas las filas y que las sumas coincidan con la caja.
3. Anota en `233_tipos.md` qué método usaste y las cifras **después de corregir**.

**Criterios de comprobación:**
- en la copia, `SUMA` de `cantidad` = 20 y `SUMA` de `importe` = 1,010.00;
- `producto_id` sigue siendo **texto** y conserva sus ceros a la izquierda (`0101`, no `101`);
- `233_caja_papeleria.xlsx` queda sin cambios.

## Preguntas de comprensión (una o dos frases)

1. Antes de corregir, ¿por qué `SUMA` dio menos que el total de la caja, y por qué Excel no mostró ningún error?
2. ¿Por qué `producto_id` debe quedarse como texto aunque parezca número? ¿Qué se perdería si lo conviertes?
3. Excel guarda las fechas como números. ¿Cómo lo comprobaste, y qué puedes hacer con una fecha guardada así que no podrías con una fecha guardada como texto?

**Lo que repasas:**
- totales de control (230);
- claves como texto, igual que `pedido_id` y `producto_id` en tu Proyecto 6;
- contar filas frente a contar valores, como `COUNT(*)` y `COUNT(columna)` en SQL.
