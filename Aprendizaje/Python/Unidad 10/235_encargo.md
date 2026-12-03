# Ejercicio 235. Búsquedas y errores

En SQL relacionas dos tablas con un `JOIN` por una clave. En una hoja de cálculo se hace lo mismo con una **búsqueda**: para cada fila de ventas, Excel busca su `producto_id` en el catálogo y trae la categoría.

Una búsqueda puede fallar de dos formas:
- **ruidosa:** el ID no existe y aparece `#N/A`;
- **silenciosa:** el ID existe **dos veces** y Excel trae el primero, sin avisar.

## La idea (una sola)

Una búsqueda por ID tiene que **mostrar** lo que no encuentra y **revisar** que la clave sea única. Ocultar el `#N/A` con un vacío hace que el problema desaparezca de la vista, pero no de los datos.

| Situación | Qué hace la búsqueda | Equivalente en tu Proyecto 6 |
| --- | --- | --- |
| El ID no está en el catálogo | `#N/A` | Prueba `relationships` (230) |
| El ID está repetido en el catálogo | Trae el **primero**, sin error | Prueba `unique` (230) |

**Por qué importa en equipos reales:** un reporte con `#N/A` se nota y se corrige. Un reporte donde alguien escondió los errores con un vacío, o donde un catálogo duplicado eligió una categoría al azar, llega a la gerencia con cifras incorrectas que nadie cuestiona.

**Términos nuevos:**
- **Búsqueda (lookup):** traer un dato de otra tabla usando una clave común. Es el `JOIN` de las hojas de cálculo.
- **Faltante:** una clave de la tabla de hechos que no existe en el catálogo.
- **Duplicado:** una clave que aparece más de una vez en una tabla donde debería ser única.

## Funciones nuevas

Tu Excel es Microsoft 365 en español, así que tiene `BUSCARX` (en inglés, `XLOOKUP`). Si no encuentra la clave muestra `#N/D` (en inglés, `#N/A`).

| Función | Qué recibe | Qué devuelve | En español |
| --- | --- | --- | --- |
| `=XLOOKUP(clave, rango_donde_buscar, rango_a_devolver)` | La clave, la columna donde buscarla y la columna de la que se trae el dato | El dato de la **primera** fila que coincide, o `#N/A` | `BUSCARX` |
| `=XLOOKUP(clave, rango_donde_buscar, rango_a_devolver, "TEXTO")` | Lo mismo, más un cuarto argumento | `"TEXTO"` en lugar de `#N/A` si no la encuentra | `BUSCARX` |
| `=COUNTIF(rango, valor)` | Un rango y un valor | Cuántas celdas del rango son iguales a ese valor | `CONTAR.SI` |

**Para usar otra hoja:** se escribe el nombre de la hoja y un `!` antes del rango, por ejemplo `catalogo!$A$2:$A$7`.

Los rangos de búsqueda van con `$`, como aprendiste en el 234: al arrastrar la fórmula, la fila de la clave cambia, pero el catálogo no.

## Ejemplo (otros datos)

Una biblioteca relaciona sus préstamos con su lista de socios. Abre un libro **nuevo y vacío** y escribe:

| Celda | Escribe | Celda | Escribe | Celda | Escribe |
| --- | --- | --- | --- | --- | --- |
| A1 | `socio_id` | B1 | `libro` | | |
| A2 | `S01` | B2 | `Ficciones` | | |
| A3 | `S02` | B3 | `Rayuela` | | |
| A4 | `S09` | B4 | `Aura` | | |
| D1 | `socio_id` | E1 | `nombre` | | |
| D2 | `S01` | E2 | `Ana` | | |
| D3 | `S02` | E3 | `Luis` | | |
| D4 | `S02` | E4 | `Lucía` | | |

**Búsqueda simple:** en C2 escribe `=XLOOKUP(A2,$D$2:$D$4,$E$2:$E$4)` y arrástrala hasta C4.

| Celda | Resultado | Por qué |
| --- | --- | --- |
| C2 | `Ana` | `S01` está una vez |
| C3 | `Luis` | `S02` está **dos** veces y trae la primera, sin avisar |
| C4 | `#N/A` | `S09` no existe en la lista de socios |

**Faltante visible:** cambia C2 por `=XLOOKUP(A2,$D$2:$D$4,$E$2:$E$4,"SIN SOCIO")` y arrástrala de nuevo. Ahora C4 dice `SIN SOCIO`. Ya no es un error de fórmula, pero sigue a la vista y se puede contar:

| Celda | Fórmula | Resultado |
| --- | --- | --- |
| G1 | `=COUNTIF(C2:C4,"SIN SOCIO")` | `1` |

**Duplicados:** en F2 escribe `=COUNTIF($D$2:$D$4,D2)` y arrástrala hasta F4.

| Celda | Resultado | Por qué |
| --- | --- | --- |
| F2 | `1` | `S01` es única |
| F3 | `2` | `S02` está repetida |
| F4 | `2` | `S02` está repetida |

Cualquier resultado mayor que 1 es una clave duplicada. Este libro de ejemplo no se entrega.

## Tu práctica (3 pasos)

La gerente quiere las ventas de la semana por categoría. La categoría no viene en las ventas: hay que traerla del catálogo.

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Datos con dos hojas, `ventas` y `catalogo` (preparados por el docente, **no se modifican**) | `Unidad 10/` | `235_ventas_catalogo.xlsx` |
| Tu copia con búsquedas | `Unidad 10/` | `235_busquedas.xlsx` |
| Tus notas | `Unidad 10/` | `235_busquedas.md` |

Abre `235_ventas_catalogo.xlsx` y guárdalo de inmediato como `235_busquedas.xlsx`. Trabaja solo en la copia.

**Paso 1. Trae la categoría.**
1. En la hoja `ventas`, en `G2`, escribe un `XLOOKUP` que busque el `producto_id` en la hoja `catalogo` y traiga su `categoria`. Arrástrala hasta `G11`.
2. En `235_busquedas.md`, anota cuántas filas dieron `#N/A` y con qué `producto_id`.

**Paso 2. Deja el faltante a la vista.**
1. Cambia la fórmula para que, si no encuentra el ID, escriba `SIN CATALOGO`. Vuelve a arrastrarla.
2. Debajo de la tabla, cuenta con `COUNTIF` cuántas líneas quedaron `SIN CATALOGO`.
3. Anota en `235_busquedas.md` el conteo y el importe de esas líneas.

**Paso 3. Busca duplicados en el catálogo.**
1. En la hoja `catalogo`, en `D2`, cuenta con `COUNTIF` cuántas veces aparece cada `producto_id` en la columna A. Arrástrala hasta el final.
2. Anota en `235_busquedas.md`:
   - qué ID está duplicado y qué categorías tiene;
   - qué categoría le asignó tu `XLOOKUP` en las ventas, y cuántas líneas de venta tiene ese producto.

**Criterios de comprobación:**
- ninguna celda de `G2:G11` muestra `#N/A` y ninguna quedó vacía;
- el conteo de `SIN CATALOGO` coincide con las filas que dieron `#N/A` en el paso 1;
- el duplicado está identificado con su conteo de `COUNTIF`;
- `235_ventas_catalogo.xlsx` queda sin cambios.

**No corrijas el catálogo.** Decidir cuál categoría es la buena le corresponde al dueño de los datos. Tu trabajo es dejar el problema a la vista y documentado.

Al terminar, **guarda y cierra Excel** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué es mejor escribir `SIN CATALOGO` que ocultar el error con una celda vacía?
2. Con el ID duplicado, `XLOOKUP` no dio error. ¿Qué devolvió, por qué, y por qué es más peligroso que un `#N/A`?
3. En tu Proyecto 6, ¿qué prueba de dbt habría detectado el problema del paso 2 y cuál el del paso 3?

**Lo que repasas:**
- referencias absolutas (234);
- claves como texto (233);
- `JOIN`, faltantes y fanout (210 y 231);
- las pruebas `relationships` y `unique` (230).
