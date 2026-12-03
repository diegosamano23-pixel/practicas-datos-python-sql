# Ejercicio 240. Parámetros de consulta

Tu informe del 239 lee tres CSV con su ruta **escrita dentro** de cada consulta. Cuando la caja mande la semana siguiente en otra carpeta, tendrías que abrir las tres consultas y cambiar la ruta en cada una. Con tres consultas es molesto; con veinte, alguien se equivoca en una.

## La idea (una sola)

Un **parámetro** es un valor con nombre que varias consultas usan. Lo cambias **en un solo lugar** y todas las consultas que lo usan se actualizan.

| Sin parámetro | Con parámetro |
| --- | --- |
| Cada `Origen` tiene la ruta completa escrita | Cada `Origen` dice `carpeta_datos & "caja_centro.csv"` |
| Cambiar de semana = editar 3 consultas | Cambiar de semana = editar 1 valor |

Es la misma idea que `profiles.yml` en dbt o que una variable en Python: el código no cambia, cambia el valor que recibe.

**Por qué importa en equipos reales:** el mismo informe tiene que funcionar con otra carpeta, otro periodo o en la computadora de otra persona. Si la ruta está escrita en cada paso, el informe no es reproducible. Con un parámetro, el README solo dice «cambia `carpeta_datos`».

**Términos nuevos:**
- **Parámetro:** un valor con nombre, tipo y valor actual, que las consultas pueden usar en lugar de un texto fijo.
- **Valor codificado (*hardcoded*):** un valor escrito directamente dentro del código o de un paso. Hay que buscarlo y cambiarlo a mano en cada lugar donde aparece.
- **Barra de fórmulas:** la línea arriba de la tabla, en Power Query, que muestra el código M del paso seleccionado.

## Herramientas nuevas (Power BI en español)

| Dónde | Qué hace |
| --- | --- |
| Power Query: **Inicio > Administrar parámetros > Nuevo parámetro** | Crea un parámetro: nombre, tipo y valor actual |
| Power Query: **Vista > Barra de fórmulas** | Muestra el código M del paso seleccionado, para editarlo |
| Vista de informe: **Inicio > Transformar datos (flecha) > Editar parámetros** | Cambia el valor del parámetro sin abrir Power Query |

**Sintaxis M nueva**, solo la necesaria. En un CSV, el paso `Origen` se ve así en la barra de fórmulas:

```text
= Csv.Document(File.Contents("C:\...\archivo.csv"), [Delimiter=",", Columns=3, Encoding=65001, QuoteStyle=QuoteStyle.None])
```

- `File.Contents(...)` lee el archivo de esa ruta.
- Para usar un parámetro, se cambia el texto entre comillas por **el nombre del parámetro**, sin comillas.
- `&` une dos textos, como el `+` de dos cadenas en Python.

```text
= Csv.Document(File.Contents(carpeta_datos & "archivo.csv"), [Delimiter=",", Columns=3, Encoding=65001, QuoteStyle=QuoteStyle.None])
```

Lo demás del paso (`Delimiter`, `Columns`, `Encoding`) **no se toca**.

## Ejemplo (otros datos)

Usa `237_ejemplo_multas.csv` (5 multas de diciembre, semana 1, total 80) y [`240_ej_multas_dic.csv`](240_ej_multas_dic.csv) (3 multas de otra semana, total 45), los dos en `Unidad 10/`. Tienen las mismas columnas. No se entrega.

1. En un informe nuevo, carga `237_ejemplo_multas.csv` con **Transformar datos**.
2. **Inicio > Administrar parámetros > Nuevo parámetro:**
   - **Nombre:** `archivo_multas`;
   - **Tipo:** Texto;
   - **Valor actual:** la ruta completa de `237_ejemplo_multas.csv`. Para copiarla, en el Explorador de archivos haz clic derecho sobre el archivo > **Copiar como ruta de acceso**, y pégala **sin las comillas**.

   Aceptar. A la izquierda aparece `archivo_multas` con un ícono distinto.
3. Selecciona la consulta `237_ejemplo_multas`, activa **Vista > Barra de fórmulas** y haz clic en el paso **Origen**. En la barra, reemplaza `"C:\...\237_ejemplo_multas.csv"`, **con todo y comillas**, por `archivo_multas`. Presiona Enter. La tabla se ve igual: 5 filas.
4. **Cerrar y aplicar.** En la vista de informe, crea una Tarjeta con la suma de `multa`, con unidades «Ninguno»: **80**.
5. **Inicio > Transformar datos (flecha) > Editar parámetros.** Cambia el valor por la ruta de `240_ej_multas_dic.csv`. Aceptar y **Aplicar cambios**. La tarjeta muestra **45**.

No editaste ningún paso para cambiar de archivo: solo el valor del parámetro.

## Tu práctica (3 pasos)

El docente preparó dos carpetas con **los mismos nombres de archivo**, como llegarían cada semana:

| Carpeta en `Unidad 10/` | Contenido | Totales de la caja |
| --- | --- | --- |
| `240_semana1/` | `caja_centro.csv`, `caja_norte.csv` y `catalogo.csv` (los mismos datos del 239) | 10 líneas y 1,010.00 |
| `240_semana2/` | Los mismos tres nombres, con la semana siguiente | 6 líneas y 860.00 |

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu informe con parámetro | `Unidad 10/` | `240_ventas_parametro.pbix` |
| Tus notas | `Unidad 10/` | `240_parametro.md` |

**Paso 1. Crea el parámetro.**
1. Abre tu `239_ventas_semana.pbix` y guárdalo de inmediato como `240_ventas_parametro.pbix`. Trabaja solo en la copia.
2. En Power Query, crea el parámetro `carpeta_datos` (Texto). Su valor actual es la ruta de la carpeta `240_semana1`, **terminada en `\`**.

**Paso 2. Usa el parámetro en los tres orígenes.**
1. En cada una de las tres consultas de CSV, cambia el paso **Origen** para que use `carpeta_datos & "nombre_del_archivo.csv"`, con los nombres nuevos: `caja_centro.csv`, `caja_norte.csv` y `catalogo.csv`.
2. **Cerrar y aplicar.** Comprueba con tus tarjetas que el resultado final sigue en **10 filas y 1,010.00**.
3. En `240_parametro.md`, copia la fórmula del paso Origen de **una** de las consultas, antes y después del cambio. En la de antes, cambia tu ruta por `C:\...\` si quieres.

**Paso 3. Cambia de semana.**
1. Desde la vista de informe, edita el parámetro para que apunte a `240_semana2\` y aplica los cambios.
2. Anota en `240_parametro.md`:
   - las filas y el total de la semana 2;
   - si coinciden con la caja;
   - cuántos pasos editaste para cambiar de semana.
3. Guarda el informe apuntando a la semana 2.

**Criterios de comprobación:**
- semana 1: 10 filas y 1,010.00; semana 2: 6 filas y 860.00;
- las tres consultas usan `carpeta_datos` en su `Origen`;
- para cambiar de semana solo se editó el parámetro;
- los CSV de las dos carpetas siguen sin cambios.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Qué problema resuelve el parámetro? Da un ejemplo distinto al de cambiar de semana.
2. ¿Por qué el valor de `carpeta_datos` tiene que terminar en `\`? ¿Qué pasaría si no?
3. La semana 2 trae un catálogo **sin** el duplicado. ¿Tu paso «Quitar duplicados» estorba o sigue siendo útil? ¿Por qué?

**Lo que repasas:**
- pasos aplicados y actualizar (237 y 238);
- anexar, combinar y quitar duplicados (239);
- credenciales y configuración fuera del código (`profiles.yml`, 230 y 237);
- totales de control (230).
