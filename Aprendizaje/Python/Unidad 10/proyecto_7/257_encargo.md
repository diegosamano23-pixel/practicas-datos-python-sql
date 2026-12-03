# Ejercicio 257. Proyecto 7: construcción

En el 256 acordaste con Laura **qué** se mide y **cómo se verá**. Ahora lo construyes en Power BI. Las fichas de métrica funcionan como un **contrato**: cada medida que escribas debe corresponder a una ficha y dar su valor de control. El boceto dice qué va en la página. Si algo no está en las fichas ni en el boceto, no se construye.

## La idea (una sola)

Tu ficha de `Margen bruto` multiplica `ventas[cantidad]` por `productos[costo_unitario]`: dos columnas de **tablas distintas**. Dentro de un iterador como `SUMX` (253), DAX recorre `ventas` fila por fila, pero desde esa fila **no ve** las columnas de `productos`, aunque exista la relación. Para traerlas se usa `RELATED`:

| Dónde estás | Qué escribes | Qué devuelve |
| --- | --- | --- |
| Una fila de `ventas` (lado **varios**) | `RELATED(productos[costo_unitario])` | El costo del **único** producto de esa línea, siguiendo la relación hacia el lado **uno** |
| Una fila de `ventas` sin `RELATED` | `productos[costo_unitario]` | **Error**: no hay un solo valor, porque la columna tiene 17 costos |

Es lo mismo que hiciste en SQL en tu `256_control.py`: `JOIN productos p ON v.producto_id = p.producto_id` y después `v.cantidad * p.costo_unitario`. En el modelo, la relación ya está hecha, y `RELATED` la usa fila por fila.

**Por qué importa en equipos reales:** en un modelo en estrella (241), los precios, costos y atributos viven en las dimensiones, no en los hechos. Así se guardan una sola vez y se corrigen en un solo lugar. Las medidas que combinan hechos con dimensiones, como el costo o el margen, se escriben con un iterador y `RELATED`.

**Términos nuevos:**
- **`RELATED`:** función DAX que, desde una fila del lado varios, devuelve el valor de una columna de la tabla del lado uno, siguiendo una relación que ya existe. Solo funciona donde hay una fila actual: dentro de un iterador o en una columna calculada (243).
- **Trazabilidad de métricas:** poder seguir cada número del tablero hasta su ficha, su fórmula y su valor de control. En equipos reales, así se responde «¿de dónde sale este número?».

## Herramientas

| Dónde | Qué hace |
| --- | --- |
| `RELATED(tabla[columna])` dentro de `SUMX` | Trae el valor del lado uno para cada fila que recorre el iterador |
| **Gráfico de líneas y de columnas agrupadas** (panel **Visualizaciones**) | Columnas para una medida y línea para otra, cada una con su eje. Sirve para poner Ventas (pesos) y Participación en línea % (porcentaje) en una sola vista |

Ya conoces lo demás:
- el parámetro `carpeta_datos` (240);
- el calendario marcado y Fecha y hora automáticas desactivada (242);
- las relaciones (241);
- `DIVIDE` (247), `DATEADD` (248) y la variación (249);
- Editar interacciones y segmentaciones (251);
- la fecha de corte (254).

**Archivo nuevo de datos:** `datos/calendario.csv`. Tiene una fila por día del 2025-12-01 al 2026-11-30 (365 días), con las columnas `fecha`, `anio`, `mes_num` y `anio_mes` (texto `2026-11`). Lo generé con el mismo `generar_datos_docente.py`, sin azar. Los otros tres archivos no cambiaron: comprobé que sus hashes siguen iguales.

## Ejemplo (otros datos)

Usa la biblioteca: [`257_ej/libros.csv`](../257_ej/libros.csv) (libro, título y multa diaria) y [`257_ej/retrasos.csv`](../257_ej/retrasos.csv) (cada retraso, con su libro y sus días). No se entrega.

1. En un informe nuevo, carga los dos CSV. Comprueba la relación `libros[libro_id]` (uno) → `retrasos[libro_id]` (varios).
2. Crea una medida **sin** `RELATED`:

   ```text
   Multas (mal) = SUMX(retrasos, retrasos[dias] * libros[multa_diaria])
   ```

   Power BI la marca con error: no puede determinar un solo valor para la columna `multa_diaria` de la tabla `libros`. Bórrala.
3. Crea la medida con `RELATED`:

   ```text
   Multas = SUMX(retrasos, retrasos[dias] * RELATED(libros[multa_diaria]))
   ```

   - En una **Tarjeta** muestra **43**: 3 × 5 + 1 × 10 + 2 × 5 + 4 × 2.
   - En una **Tabla** con `libros[titulo]`: Novela 25, Atlas 10 y Revista 8.

   Por fila, `SUMX` recorre los retrasos, y en cada uno `RELATED` trae la multa diaria de **su** libro.
4. La misma cuenta en SQL, para compararla con tu control. Es un fragmento: requiere las tablas `retrasos` y `libros` cargadas, por ejemplo en SQLite en memoria (252):

   ```sql
   SELECT SUM(r.dias * l.multa_diaria) AS multas   -- 43
   FROM retrasos r
   JOIN libros l ON r.libro_id = l.libro_id;
   ```

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Datos (preparados por el docente, **no se modifican**) | `proyecto_7/datos/` | `ventas.csv`, `productos.csv`, `sucursales.csv`, `calendario.csv` |
| Tus fichas y tu boceto (del 256) | `proyecto_7/` | `256_requerimientos.md` |
| Tu tablero | `proyecto_7/` | `257_tablero.pbix` |
| Tu script de control | `proyecto_7/` | `257_control.py` |
| Tus comprobaciones | `proyecto_7/` | `257_construccion.md` |

Este es un **informe nuevo**.

**Paso 1. Modelo.**
1. Crea el parámetro `carpeta_datos` con la ruta completa de `proyecto_7\datos\`, terminada en `\` (240). Carga los cuatro CSV con `carpeta_datos & "archivo.csv"`.
2. Revisa los tipos en Power Query:
   - fechas: Fecha;
   - `cantidad`, `precio_unitario`, `precio_lista`, `costo_unitario`, `ticket_id`, `linea`, `anio` y `mes_num`: Número entero;
   - lo demás: Texto.
3. Desactiva **Fecha y hora automáticas** y marca `calendario` como tabla de fechas (242).
4. Crea o comprueba tres relaciones, todas con dirección de filtro **única**:
   - `productos[producto_id]` (uno) → `ventas[producto_id]` (varios);
   - `sucursales[sucursal_id]` (uno) → `ventas[sucursal_id]` (varios);
   - `calendario[fecha]` (uno) → `ventas[fecha]` (varios).

**Paso 2. Medidas desde las fichas.**
1. Crea una medida por ficha, con la fórmula y el formato de **tu** ficha:
   - `Ventas`;
   - `Margen bruto` (pesos);
   - `Margen bruto %`;
   - `Ticket promedio`;
   - `Participación en línea %`.

   Donde tu ficha multiplica por `productos[costo_unitario]`, usa `RELATED`. Puedes reutilizar medidas dentro de otras, por ejemplo `[Ventas]` y `[Margen bruto]`.
2. Crea también las medidas de apoyo:
   - `Tickets`;
   - `Datos hasta` (254);
   - `Ventas mes anterior` y `Var. % mes anterior` (248 y 249).
3. En `257_control.py`, con el método del 256, calcula:
   - las ventas de **cada mes**;
   - el margen bruto en pesos **por sucursal** en noviembre de 2026;
   - la variación % de noviembre contra octubre y de junio contra mayo.
4. En `257_construccion.md`, haz una tabla de control `Medida | Filtro | Power BI | Control | ¿Coincide?`. Incluye:
   - las 5 medidas de las fichas con Mes = `2026-11`;
   - el margen bruto de las 3 sucursales en noviembre;
   - `Var. % mes anterior` en `2026-11` y en `2026-06`.

   Si algo no coincide, corrige la medida antes de seguir. No ajustes el control.

**Paso 3. La página del boceto.**
1. Arma la página como en tu boceto:
   - título y tarjeta `Datos hasta`;
   - tarjetas de `Ventas`, `Margen bruto %`, `Ticket promedio` y `Participación en línea %`;
   - la evolución mensual por `calendario[anio_mes]`;
   - la perspectiva por sucursal, con `Margen bruto` en pesos y `Margen bruto %`;
   - la perspectiva por categoría y canal.
2. Agrega las segmentaciones de tu boceto: Mes (`calendario[anio_mes]`), Sucursal, Canal y Categoría.
3. Con **Formato > Editar interacciones**, haz que la segmentación de Canal **no afecte** la tarjeta de `Participación en línea %`, como decidiste en tu ficha.
4. Prueba con Mes = `2026-11` y Canal = `Mostrador`. Anota en `257_construccion.md` qué muestran `Ventas` y `Participación en línea %`.
5. Quita las selecciones, guarda y cierra Power BI.

**Criterios de comprobación:**
- modelo con cuatro tablas, tres relaciones de uno a varios con filtro único, calendario marcado y Fecha y hora automáticas desactivada;
- sin filtros (año completo): `Ventas` 2,514,459; `Margen bruto` 969,706; `Margen bruto %` 38.57 %; `Tickets` 7,380; `Ticket promedio` 340.71; `Participación en línea %` 17.20 %; `Datos hasta` 30/11/2026;
- con Mes = `2026-11`: 220,162; 83,287; 37.83 %; 661; 333.07; 20.00 %;
- margen bruto de noviembre: Centro 34,170; Norte 32,001; Sur 17,116;
- `Var. % mes anterior`: 2.67 % en noviembre (octubre: 214,429) y −21.48 % en junio (mayo: 194,673);
- con Canal = `Mostrador` en noviembre: `Ventas` 176,120 y `Participación en línea %` se queda en 20.00 %;
- el script de control da los mismos valores, y la tabla de control los compara uno por uno;
- la página sigue tu boceto: cada visual corresponde a una petición, y no hay visuales que no estén en el boceto;
- los archivos de `datos/` siguen sin cambios.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué tu medida `Margen bruto` necesita `RELATED` y `Ventas` no?
2. Sin ningún mes seleccionado, ¿qué muestra `Var. % mes anterior`? ¿Por qué ese número no le sirve a Laura?
3. En noviembre, ¿qué sucursal deja más margen bruto en pesos y cuál tiene el mayor margen %? ¿Qué le dirías a Laura si pregunta «cuál nos deja más ganancia»?

**Lo que repasas:**
- modelo en estrella y relaciones (241);
- calendario y tabla de fechas (242);
- columna calculada frente a medida (243);
- `SUMX` (253) y `DIVIDE` (247);
- `DATEADD` y variación (248 y 249);
- Editar interacciones (251);
- consulta de control (252);
- fecha de corte (254);
- tus fichas y tu boceto (256).
