# Ejercicio 239. Combinar y anexar consultas

Ahora la caja manda **un archivo por sucursal**, y la categoría del producto vive en un **catálogo aparte**. Para el informe necesitas una sola tabla con todas las ventas y su categoría. En Power Query eso se hace con dos operaciones distintas que es fácil confundir.

## La idea (una sola)

| Operación | Qué hace | Filas del resultado | Equivalente en SQL |
| --- | --- | --- | --- |
| **Anexar** | Pone una tabla **debajo** de otra con las mismas columnas | La suma de las filas de ambas | `UNION ALL` |
| **Combinar** | Agrega **columnas** de otra tabla, buscando por una clave | Las de la tabla izquierda, **si la clave es única** en la otra | `LEFT JOIN` |

Cada operación tiene su comprobación:
- **después de anexar:** filas del resultado = suma de las filas de las partes;
- **después de combinar:** las filas no deben cambiar. Si aumentan, la clave está repetida en la otra tabla (**fanout**, como en el 210 y el 231). A diferencia de `BUSCARX` (235), una combinación **no elige la primera coincidencia**: duplica la fila.

**Por qué importa en equipos reales:** juntar archivos de varias sucursales y enriquecerlos con un catálogo es de lo más común en BI. Un catálogo con una clave repetida infla las ventas sin dar ningún error. Contar filas y comparar el total antes y después atrapa el problema en segundos.

**Términos nuevos:**
- **Anexar (append):** apilar filas de consultas con las mismas columnas.
- **Combinar (merge):** unir columnas de otra consulta por una clave, como un `JOIN`.
- **Externa izquierda:** el tipo de combinación que conserva todas las filas de la tabla izquierda, haya o no coincidencia. Es el `LEFT JOIN`.

## Herramientas nuevas (Power BI en español)

Están en el editor de Power Query (**Inicio > Transformar datos**).

| Dónde | Qué hace |
| --- | --- |
| **Inicio > Anexar consultas > Anexar consultas para crear una nueva** | Crea una consulta nueva con las filas de las consultas elegidas |
| **Inicio > Combinar consultas** | Une la consulta actual con otra por la columna clave. Eliges la clave en las dos tablas y el **tipo de combinación** |
| Ícono de doble flecha en el encabezado de la columna combinada | **Expande** la columna: eliges qué campos de la otra tabla traer |
| **Inicio > Quitar filas > Quitar duplicados** | Deja una sola fila por valor de la columna seleccionada. Conserva la **primera** |

Al combinar, el cuadro de diálogo muestra abajo un aviso como «La selección coincide con X de Y filas de la primera tabla». Es la primera comprobación: X debería ser igual a Y. Si X es menor, hay claves **faltantes** (235). Ojo: ese aviso **no detecta duplicados**, porque una fila con dos coincidencias cuenta como una sola coincidencia. Para los duplicados hay que contar las filas del resultado.

## Ejemplo (otros datos)

Una biblioteca tiene sus préstamos en un archivo por mes y sus socios en otro. Usa estos tres archivos de `Unidad 10/` (no se entregan):

```text
239_ej_prestamos_ene.csv     239_ej_prestamos_feb.csv     239_ej_socios.csv
socio_id,libro               socio_id,libro               socio_id,nombre
S01,Ficciones                S03,Aura                     S01,Ana
S02,Rayuela                  S01,Pedro Páramo             S02,Luis
                                                          S03,Marta
                                                          S02,Lucía
```

1. En un informe nuevo, carga los tres con **Obtener datos > Texto o CSV** y elige **Transformar datos**. Quedan tres consultas a la izquierda.
2. **Anexar:** con `239_ej_prestamos_ene` seleccionada, ve a **Inicio > Anexar consultas > Anexar consultas para crear una nueva**. Elige **Dos tablas** y agrega `239_ej_prestamos_feb`. Aparece la consulta `Anexar1` con **4** filas: 2 + 2.
3. **Combinar:** con `Anexar1` seleccionada, ve a **Inicio > Combinar consultas**.
   - Arriba ya está `Anexar1`. Haz clic en la columna `socio_id`.
   - Abajo elige `239_ej_socios` y haz clic en su `socio_id`.
   - **Tipo de combinación:** Externa izquierda. Aceptar.
4. Aparece una columna nueva. Haz clic en su doble flecha, deja solo `nombre` y quita la marca de «Usar el nombre de columna original como prefijo». Aceptar.
5. **Comprueba:** `Anexar1` ahora tiene **5** filas, no 4. `S02` (Rayuela) aparece dos veces, con Luis y con Lucía. Es fanout.
6. **Corrige:** el responsable de los socios confirma que S02 es Luis.
   - Selecciona la consulta `239_ej_socios` y la columna `socio_id`.
   - Ve a **Inicio > Quitar filas > Quitar duplicados**. Queda la primera fila: Luis.
   - Vuelve a `Anexar1`: tiene **4** filas otra vez.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Ventas de cada sucursal y catálogo (preparados por el docente, **no se modifican**) | `Unidad 10/` | `239_caja_centro.csv`, `239_caja_norte.csv` y `239_catalogo.csv` |
| Tu informe | `Unidad 10/` | `239_ventas_semana.pbix` |
| Tus notas | `Unidad 10/` | `239_combinar.md` |

Totales de la caja para la semana: 10 líneas y 1,010.00.

**Paso 1. Carga y anexa.**
1. En un informe nuevo, carga los tres CSV con **Transformar datos**.
2. En las tres consultas, deja `producto_id` como **Texto**, con «Reemplazar actual», como en el 238.
3. Anexa `239_caja_centro` y `239_caja_norte` en una consulta nueva y llámala `ventas_semana`. Para renombrarla, haz doble clic en su nombre, en la lista de la izquierda.
4. En `239_combinar.md`, anota las filas de cada parte y del resultado.

**Paso 2. Combina con el catálogo.**
1. En `ventas_semana`, combina con `239_catalogo` por `producto_id`, con el tipo **Externa izquierda**. Anota el aviso «coincide con X de Y filas».
2. Expande solo `categoria`.
3. Haz clic en **Cerrar y aplicar** y, en la vista de informe, crea dos Tarjetas sobre `ventas_semana`:
   - la **suma** de `importe`;
   - el **recuento** de `folio`. Si la tarjeta muestra «Primero», cámbialo con la flecha del campo, en el panel de Visualizaciones, a **Recuento**.

   En las dos tarjetas, ve a **Formato > Valor de llamada > Unidades de visualización** y elige **Ninguno**. Así ves la cifra exacta y no «1.01 mil».
4. Anota en `239_combinar.md` las filas y el total después de combinar, y compáralos con la caja.

**Paso 3. Encuentra la causa y corrige.**
1. En el editor, revisa `239_catalogo` con **Distribución de columnas** y encuentra la clave repetida. Anota cuál es y qué categorías tiene.
2. La gerente confirma que la **pluma es Escritura**. Quita el duplicado en la consulta del catálogo y confirma que la fila que se queda es la de Escritura.
3. Vuelve a **Cerrar y aplicar**. Anota las filas y el total finales. Guarda como `239_ventas_semana.pbix`.

**Criterios de comprobación:**
- después de anexar: 6 + 4 = 10 filas;
- al final: 10 filas y 1,010.00, igual que la caja;
- `producto_id` es Texto en las tres consultas;
- los tres CSV siguen sin cambios.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Qué diferencia hay entre anexar y combinar, y cuál es su equivalente en SQL?
2. La combinación era externa izquierda, que conserva las filas de la izquierda. ¿Por qué aumentaron las filas?
3. ¿Qué comprobación harías siempre después de anexar, y cuál después de combinar?

**Lo que repasas:**
- `UNION ALL` (237) y `LEFT JOIN` con fanout (210 y 231);
- claves duplicadas (235) y la prueba `unique` (230);
- tipos de dato en Power Query (238);
- totales de control (230 y 236).
