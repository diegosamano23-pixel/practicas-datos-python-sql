# Ejercicio 250. Diseño visual

Hasta ahora tus páginas de Power BI eran tablas de comprobación. Ahora haces la **primera página que vería la gerente**. Ya tienes las medidas correctas; falta presentarlas para que se entiendan en 10 segundos, sin engañar.

## La idea (una sola)

Cada objeto visual responde **una pregunta**, y su diseño sirve a esa pregunta:

| Decisión | Regla | Ejemplo |
| --- | --- | --- |
| **Tipo de gráfico** | Lo elige la pregunta | Comparar categorías: barras. Evolución en el tiempo: líneas. Una cifra clave: tarjeta |
| **Jerarquía** | Lo más importante va arriba a la izquierda y es más grande | Las tarjetas de KPI arriba; el detalle abajo |
| **Unidades y formato** | Cada número dice su unidad, con los decimales justos | `$5,250`, `−2.05 %`, `−1.41 p.p.` |
| **Escala** | Las barras empiezan en **0** | Con el eje en 3,000, una diferencia de 10 pesos parece enorme |
| **Contexto** | El periodo y la fecha de corte están a la vista | «Corte: 20 nov 2026. Del 1 al 20 de cada mes» |
| **Accesibilidad** | No depender solo del color; títulos claros; texto alternativo | Etiquetas de datos, además de los colores |

**Por qué importa en equipos reales:** un tablero se juzga en segundos. Si la gerente tiene que adivinar la unidad, el periodo o qué barra es más grande, deja de usarlo, o peor, lo malinterpreta. Un eje recortado es la forma más común de engañar sin querer.

**Términos nuevos:**
- **Jerarquía visual:** el orden en que el ojo recorre la página. Se controla con la posición, el tamaño y el contraste.
- **Eje truncado:** un eje que no empieza en 0. En barras exagera las diferencias.
- **Texto alternativo:** una descripción del visual que leen los lectores de pantalla, para personas con discapacidad visual.
- **Etiquetas de datos:** el valor escrito sobre la barra o el punto, para no depender de leer el eje.

## Herramientas nuevas (Power BI en español)

| Dónde | Qué hace |
| --- | --- |
| Visualizaciones: **Gráfico de barras agrupadas**, **Gráfico de líneas**, **Tarjeta**, **Cuadro de texto** (en **Insertar**) | Los tipos que usarás |
| Selecciona una medida > **Herramientas de medidas > Formato** y **decimales** | Formato de la medida en todo el informe: moneda, porcentaje o número |
| **Formato del objeto visual > Objeto visual > Eje Y > Rango > Mínimo** | Dónde empieza el eje |
| **Formato > Objeto visual > Etiquetas de datos** | Muestra el valor en cada barra o punto |
| **Formato > General > Título** | Título del visual: escríbelo como la pregunta que responde |
| **Formato > General > Texto alternativo** | La descripción accesible del visual |
| **Archivo > Exportar > Exportar a PDF** | Guarda la página como PDF |

## Ejemplo (otros datos)

Usa [`247_ej_sucursales.csv`](247_ej_sucursales.csv), las metas de la biblioteca, con las medidas `Préstamos` y `Meta` del ejemplo del 247. No se entrega.

1. Crea un **Gráfico de barras agrupadas** con `sucursal` en el eje y `Préstamos` y `Meta` como valores.
2. **Eje truncado:** en **Eje Y > Rango > Mínimo**, escribe `15`. La barra de centro (30) se ve cinco veces más alta que la de sur (18), aunque centro solo tiene 1.7 veces más préstamos. Regresa el mínimo a **automático** o a `0`.
3. Activa **Etiquetas de datos**: cada barra muestra su número.
4. **Título:** «¿Qué sucursal alcanzó su meta de préstamos?». **Texto alternativo:** «Barras de préstamos y meta por sucursal: centro 30 de 25, norte 12 sin meta, sur 18 de 20».
5. Fíjate en que norte no tiene barra de meta. Un cuadro de texto que diga «Norte aún sin meta» evita que alguien piense que es un error.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu tablero | `Unidad 10/` | `250_tablero.pbix` |
| La página exportada | `Unidad 10/` | `250_tablero.pdf` |
| Tus decisiones de diseño | `Unidad 10/` | `250_diseno.md` |

Abre tu `249_variacion.pbix` y guárdalo de inmediato como `250_tablero.pbix`. Agrega una **página nueva** (el **+** abajo) y llámala `Resumen`. Copia a esa página las segmentaciones de `nombre_mes` (noviembre) y `dia` (1 al 20), o vuelve a crearlas.

**Paso 1. Planea antes de construir.**
En `250_diseno.md`, escribe una tabla con los 5 elementos de la página:

| Elemento | Pregunta que responde | Tipo de visual | Por qué ese tipo |
| --- | --- | --- | --- |
| Tarjeta 1 | ¿Cuánto vendimos del 1 al 20 de noviembre? | Tarjeta | … |
| Tarjeta 2 | ¿Cuánto cambió contra el mismo tramo de octubre, en pesos? | | |
| Tarjeta 3 | ¿Y en porcentaje? | | |
| Comparación por canal | ¿Qué canal subió y cuál bajó? | | |
| Evolución diaria | ¿Cómo se comportaron los días del 1 al 20, contra octubre? | | |

**Paso 2. Construye con formato.**
1. **Formatos de las medidas:**
   - `Ventas`, `Ventas mes anterior` y `Variación`: moneda, sin decimales;
   - `Variación %`: porcentaje con 2 decimales.
2. **Arriba:** las 3 tarjetas, en fila.
3. **Abajo a la izquierda:** un **Gráfico de barras agrupadas** con `canal`, `Ventas` y `Ventas mes anterior`, con etiquetas de datos.
4. **Abajo a la derecha:** un **Gráfico de líneas** con `dia` en el eje X y `Ventas` y `Ventas mes anterior` como valores.
5. Un **Cuadro de texto** arriba con el título de la página y la frase «Corte: 20 de noviembre de 2026. Comparación del 1 al 20 de cada mes».
6. Cada visual tiene como **título** la pregunta de tu tabla y un **texto alternativo** de una frase.

**Paso 3. Revisa escala y accesibilidad, y exporta.**
1. **Prueba del eje truncado:** en el gráfico de barras, pon el **mínimo del Eje Y** en `2000` y observa web (2,115 contra 2,235). Anota qué parece y qué es en realidad. Después regrésalo a `0`.
2. Revisa que los colores de `Ventas` y `Ventas mes anterior` sean **los mismos** en el gráfico de barras y en el de líneas. Revisa también que se distingan sin depender del rojo y el verde.
3. Exporta la página `Resumen` a PDF como `250_tablero.pdf`.
4. Guarda el informe.

**Criterios de comprobación:**
- en el PDF, las tarjetas muestran `$5,250`, `-$110` (o `($110)`) y `-2.05 %`;
- el gráfico de barras empieza en 0 y tiene etiquetas: tienda 3,135 contra 3,125, y web 2,115 contra 2,235;
- el gráfico de líneas muestra los días 1 al 20;
- la fecha de corte y el periodo están visibles;
- cada visual tiene un título en forma de pregunta y texto alternativo;
- `250_diseno.md` justifica cada tipo de visual.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué un gráfico de barras debe empezar en 0, y un gráfico de líneas no siempre?
2. ¿Por qué las tarjetas van arriba y el detalle abajo?
3. Si la gerente solo viera tu página sin que tú se la explicaras, ¿qué elemento evita que piense que noviembre «se cayó»?

**Lo que repasas:**
- periodo incompleto y mismo tramo (248);
- variación absoluta y relativa, con su unidad (249);
- KPI para un usuario concreto (232);
- no afirmar más de lo que muestran los datos (242).
