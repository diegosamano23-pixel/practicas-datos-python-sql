# Ejercicio 238. Power Query: tipos y transformaciones

En el 237 cargaste tablas que ya venían limpias de tu almacén. Muchas veces no es así: llega un CSV con espacios, mayúsculas mezcladas y números con texto pegado. En el 233 lo limpiaste a mano en Excel. Aquí lo limpias en el **editor de Power Query**, con pasos que quedan guardados y se repiten solos en cada actualización.

## La idea (una sola)

En Power Query, cada transformación es un **paso** de la lista «Pasos aplicados». El archivo original **no se toca**: los pasos se aplican a la copia cada vez que actualizas. Por eso:

- la limpieza es **reproducible**: un CSV nuevo con los mismos problemas se limpia solo al darle Actualizar;
- el **orden importa**: cada paso trabaja sobre el resultado del anterior.

Es la misma idea que tus modelos `stg_` de dbt: la fuente queda intacta y la limpieza vive en código que se vuelve a ejecutar.

**Por qué importa en equipos reales:** si limpias a mano en Excel, el mes siguiente hay que repetir todo y nadie sabe qué se hizo. Con pasos visibles, otra persona puede revisar la limpieza, paso por paso, y confiar en el resultado.

**Términos nuevos:**
- **Paso aplicado:** una transformación guardada en la receta de una consulta. Se puede seleccionar para ver la tabla en ese punto, renombrar o borrar con la ✕.
- **Detección de tipos:** al cargar un CSV, Power Query agrega un paso «Tipo cambiado» con los tipos que adivinó. Puede adivinar mal.
- **Calidad de columna:** una barra bajo cada encabezado que muestra qué porcentaje de valores es válido, cuál tiene error y cuál está vacío.

## Herramientas nuevas (Power BI en español)

No es código: son opciones del editor. Ábrelo con **Inicio > Transformar datos**.

| Dónde | Qué hace |
| --- | --- |
| **Vista > Calidad de columna** y **Distribución de columnas** | Muestran bajo cada encabezado los errores y cuántos valores distintos hay |
| Icono de tipo en el encabezado (`ABC`, `123`, `1.2`, calendario) | Cambia el tipo de la columna: Texto, Número entero, Número decimal o Fecha |
| **Transformar > Formato > Recortar** | Quita los espacios al inicio y al final |
| **Transformar > Formato > minúsculas** | Pasa todo el texto a minúsculas |
| **Inicio > Reemplazar valores** | Cambia un texto por otro en la columna seleccionada |
| La ✕ junto a un paso | Borra ese paso |

**Cambiar un tipo ya detectado:** si el último paso es «Tipo cambiado» y cambias el tipo de una columna que ese paso ya tocó, Power Query pregunta **«Reemplazar actual»** o **«Agregar nuevo paso»**.
- **Reemplazar actual** corrige la detección: la columna nunca se convirtió mal.
- **Agregar nuevo paso** convierte encima de lo que ya se convirtió mal.

## Ejemplo (otros datos)

Usa [`238_ejemplo_socios.csv`](238_ejemplo_socios.csv), en `Unidad 10/`. Son las multas de una biblioteca, con 4 filas y los mismos problemas que tu práctica. No se entrega.

```text
socio_id,sucursal,multa
007,centro,10 MXN
012, Centro,20 MXN
031,NORTE,5 MXN
007,norte ,15 MXN
```

1. En un informe nuevo de Power BI: **Inicio > Obtener datos > Texto o CSV**, elige el archivo y haz clic en **Transformar datos**. Activa **Vista > Calidad de columna** y **Distribución de columnas**.
2. **Lo que adivinó Power Query:** en el paso «Tipo cambiado», `socio_id` quedó como número: `007` se ve como `7`. `multa` quedó como texto por el ` MXN`.
3. **Corrige la clave:** con «Tipo cambiado» como último paso, cambia el tipo de `socio_id` a **Texto** y elige **Reemplazar actual**. Vuelve a verse `007`.
   - Si eliges «Agregar nuevo paso», queda `7` como texto: el cero ya se había perdido.
4. **Limpia el texto:** selecciona `sucursal`, aplica **Recortar** y luego **minúsculas**. En Distribución de columnas, los valores distintos pasan de **4** a **2**: `centro` y `norte`.
5. **Prueba el orden equivocado:** cambia `multa` a **Número decimal**. La barra de calidad se pone roja: 100 % de errores, porque `10 MXN` no es un número. Borra ese paso con la ✕.
6. **Orden correcto:**
   - selecciona `multa` y usa **Reemplazar valores**: valor que buscar ` MXN` (con el espacio delante), reemplazar con nada;
   - después cambia el tipo a **Número decimal**: 0 % de errores.
7. Los **Pasos aplicados** quedan más o menos así (los nombres exactos pueden variar con la versión): `Origen`, `Encabezados promovidos`, `Tipo cambiado`, `Texto recortado`, `Texto en minúscula`, `Valor reemplazado` y `Tipo cambiado1`.
8. **Comprueba el total:** en **Inicio > Cerrar y aplicar**, en la vista de informe, elige el objeto visual **Tarjeta** y arrastra `multa` a su campo. Muestra **50**. La tarjeta solo sirve para comprobar.

El CSV sigue igual de sucio. Ábrelo con el Bloc de notas y compruébalo.

## Tu práctica (3 pasos)

La caja de la papelería mandó la semana en CSV, sin los problemas de tipo del 233, pero con otros.

| Qué | Dónde | Nombre |
| --- | --- | --- |
| CSV de la caja (preparado por el docente, **no se modifica**) | `Unidad 10/` | `238_caja_sucia.csv` |
| Tu informe con la limpieza | `Unidad 10/` | `238_caja_limpia.pbix` |
| Tus notas | `Unidad 10/` | `238_pasos.md` |

Los totales de la caja: 10 líneas, sucursales `centro` y `norte`, importe 1,010.00.

**Paso 1. Carga y revisa lo que adivinó Power Query.**
1. En un informe nuevo, carga `238_caja_sucia.csv` con **Transformar datos**. Activa Calidad de columna y Distribución de columnas.
2. En `238_pasos.md`, anota:
   - qué tipo le asignó «Tipo cambiado» a cada columna;
   - cómo se ve `producto_id`;
   - cuántos valores distintos tiene `sucursal`.

**Paso 2. Corrige tipos y texto.**
1. Corrige `producto_id` para que conserve sus ceros.
2. Limpia `sucursal` hasta que solo queden `centro` y `norte`.
3. Convierte `importe` a número decimal.
   - **Primero** intenta convertirlo directo y anota qué porcentaje de errores muestra la calidad de columna.
   - Luego borra ese paso y hazlo en el orden correcto.

**Paso 3. Comprueba y documenta.**
1. **Cerrar y aplicar.** Con una Tarjeta, comprueba que la suma de `importe` da 1,010.00. Guarda como `238_caja_limpia.pbix`.
2. En `238_pasos.md`, anota:
   - la lista de **Pasos aplicados** en orden, y qué hace cada uno en una frase;
   - los valores distintos de `sucursal` antes y después;
   - el total de la tarjeta;
   - que `238_caja_sucia.csv` sigue sin cambios.

**Criterios de comprobación:**
- `producto_id` es Texto y muestra `0101`, no `101`;
- `sucursal` tiene exactamente 2 valores distintos;
- `importe` es Número decimal, sin errores, y suma 1,010.00;
- el CSV original sigue sin cambios.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué `producto_id` perdió el cero, y por qué se corrige con «Reemplazar actual» y no con un paso nuevo al final?
2. ¿Por qué el orden importa entre «Reemplazar valores» y el cambio de tipo en `importe`?
3. Tu CSV sigue sucio. ¿Por qué eso es bueno, y qué pasa con la limpieza cuando la caja mande otro CSV con los mismos problemas y le des Actualizar?

**Lo que repasas:**
- tipos de dato y ceros a la izquierda (233);
- pasos aplicados y actualizar (237);
- totales de control (230 y 233);
- capas de limpieza que no tocan la fuente, como los modelos `stg_` (229).
