# Ejercicio 230. Proyecto 6: calidad y entrega

El 229 dejó el almacén construido. El 230 lo vuelve **confiable y entregable**. Es un solo ejercicio, dividido en tres partes cortas que se entregan una por una:

| Parte | Qué se hace | Idea nueva |
| --- | --- | --- |
| **A** | **Pruebas del almacén** | **`dbt build`: construir y probar en un solo paso** |
| B | Conciliación con la fuente | Comprobar los totales del almacén contra los archivos originales |
| C | Documentación reproducible | README del proyecto con decisiones, simplificaciones y resultados |

Las tres partes ya están en este archivo.

---

# Parte A. Pruebas del almacén

## La idea (una sola)

Ya sabes declarar pruebas (220 y 221). Hasta ahora las ejecutabas **después** con `dbt test`: primero `dbt run`, luego `dbt test`. Entre los dos pasos, una tabla mala ya estaba publicada y alguien podía consultarla.

**`dbt build`** hace todo en el orden del linaje: carga los seeds, construye cada modelo y **prueba ese modelo justo después de construirlo**. Si una prueba falla, dbt **no construye** los modelos que dependen de él: los marca como `SKIP`. Así un error no se propaga hacia abajo.

**Por qué se usa en equipos reales:** es el comando que corre en producción y en la integración continua (CI). Si el grano del hecho se rompe, el tablero que lee de él se queda con los datos de ayer, que son correctos, en lugar de mostrar cifras duplicadas.

## Sintaxis nueva

**`dbt build`** acepta la misma selección que `run` y `test`.

```powershell
..\.venv_dbt\Scripts\dbt.exe build --select +path:models/proyecto_6
```

- `path:models/proyecto_6` selecciona los modelos de esa carpeta.
- El `+` delante agrega todos sus **antecesores**: aquí, los dos seeds `p6_`. Es el mismo `+` que usaste para reparar la vista en el 229.
- Las pruebas de esos nodos entran solas.
- La salida mezcla líneas `OK loaded seed`, `OK created` y `PASS`. El resumen final cuenta los tres tipos juntos.

**Dos intervalos que se traslapan.** Dos vigencias `[a_desde, a_hasta)` y `[b_desde, b_hasta)` se traslapan cuando cada una empieza **antes** de que termine la otra:

```text
a_desde < b_hasta  AND  b_desde < a_hasta
```

Para comparar cada versión con las demás versiones del mismo producto, la tabla se une **consigo misma** (*self join*) con dos alias.

## Ejemplo ejecutable (otros datos)

Tarifas con una versión mal capturada: la segunda tarifa de `basico` empieza el 15 de mayo, antes de que termine la primera (1 de junio). Ejecútalo en una pestaña de pgAdmin, en cualquier base:

```sql
CREATE TEMP TABLE versiones_demo (tarifa_sk TEXT, plan TEXT, valido_desde DATE, valido_hasta DATE);
INSERT INTO versiones_demo VALUES
    ('basico|2026-01-01', 'basico', '2026-01-01', '2026-06-01'),
    ('basico|2026-05-15', 'basico', '2026-05-15', '9999-12-31'),
    ('premium|2026-01-01', 'premium', '2026-01-01', '9999-12-31');

-- Prueba: devuelve las parejas de versiones que se traslapan (debe dar 0 filas)
SELECT a.plan, a.tarifa_sk AS version_a, b.tarifa_sk AS version_b
FROM versiones_demo AS a
JOIN versiones_demo AS b
    ON a.plan = b.plan
   AND a.tarifa_sk < b.tarifa_sk
   AND a.valido_desde < b.valido_hasta
   AND b.valido_desde < a.valido_hasta;
```

Devuelve **1 fila**: `basico | basico|2026-01-01 | basico|2026-05-15`. La prueba fallaría.

- `a.tarifa_sk < b.tarifa_sk` evita comparar una versión consigo misma y evita que cada pareja salga dos veces (A con B y B con A).
- Si corriges la segunda versión para que empiece el `2026-06-01`, la consulta devuelve 0 filas: una versión termina el mismo día en que empieza la otra, y con `<` eso no es traslape.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Pruebas incluidas (YAML) | `ventas_analiticas/models/proyecto_6/` | `p6_pruebas.yml` |
| Prueba del grano | `ventas_analiticas/tests/` | `p6_grano_unico.sql` |
| Prueba de vigencias | `ventas_analiticas/tests/` | `p6_vigencias_sin_traslape.sql` |

Recuerda que las pruebas singulares sí usan `{{ ref() }}`, porque las ejecuta dbt. Si las copias a pgAdmin para probarlas, cambia `ref()` por `dbt_diego_dev.nombre_tabla`.

**Paso 1. Pruebas incluidas en `p6_pruebas.yml`** (formato del 220, con `relationships` y `arguments`):
- `dim_producto_p6.producto_sk`, `dim_canal_p6.canal` y `dim_fecha_p6.fecha`: `unique` y `not_null`, porque cada una es la clave de su dimensión.
- `fct_ventas_p6`:
  - `producto_sk` con `not_null` y `relationships` hacia `dim_producto_p6`;
  - `canal` con `relationships` hacia `dim_canal_p6`;
  - `fecha` con `relationships` hacia `dim_fecha_p6`.

**Paso 2. Dos pruebas singulares** (221), una regla por archivo:
- `p6_grano_unico.sql`: devuelve las combinaciones de la clave del grano de `fct_ventas_p6` que aparecen más de una vez.
- `p6_vigencias_sin_traslape.sql`: devuelve las parejas de versiones del mismo producto en `dim_producto_p6` que se traslapan. Usa la condición del ejemplo.

**Paso 3. Construye y prueba todo con `dbt build`.**

```powershell
..\.venv_dbt\Scripts\dbt.exe build --select +path:models/proyecto_6
```

- Esperado: **`PASS=20`**, que son 2 seeds, 6 modelos y 12 pruebas, con `ERROR=0` y `SKIP=0`.
- `fct_ventas_p6` corre como incremental: busca en el log cuántas filas procesó.
- En `229_consultas_pgadmin.sql` no hace falta nada nuevo. Anota el resumen de `dbt build` en un comentario al final de `p6_pruebas.yml` o mándame una captura.

## Preguntas de comprensión

1. ¿Por qué el grano de `fct_ventas_p6` necesita una prueba singular y no basta con poner `unique` en una de sus columnas?
2. ¿Qué diferencia hay entre `dbt build` y ejecutar `dbt run` y después `dbt test`? Si `p6_vigencias_sin_traslape` fallara, ¿qué pasaría con `fct_ventas_p6` y por qué conviene?
3. Si en el join de `fct_ventas_p6` hubieras usado `<=` en lugar de `<` con `valido_hasta`, ¿cuál de tus dos pruebas singulares fallaría, cuántas filas devolvería y cuáles serían? ¿La otra prueba también fallaría?

**Lo que repasas:** pruebas de claves (220), pruebas singulares (221), linaje (222), SCD 2 y vínculo temporal (213), fanout (210), modelo incremental (224), selección con `+` y `path:` (229) y la clave del grano de tu diseño (228).

---

# Parte B. Conciliación con la fuente

## La idea (una sola)

Las pruebas de la parte A revisan que el almacén sea **coherente consigo mismo**: claves únicas, relaciones válidas y vigencias sin traslape. No detectan si se **perdió o se duplicó un lote completo**. Si el script de exportación se saltara la carpeta del 12, todas las pruebas pasarían con 5 filas.

La idea nueva es **conciliar contra la fuente dentro de `dbt build`**:
1. Un script calcula **totales de control** leyendo los archivos originales, por un camino independiente del pipeline.
2. Esos totales entran al almacén como seed.
3. Una prueba singular los compara con lo que quedó en `fct_ventas_p6`.

Ya conciliaste a mano o en Python (77, 126 y 196). Ahora la conciliación corre sola en cada construcción.

**Término: totales de control.**
- **Qué son:** cifras resumidas de la fuente, como filas o unidades por día y origen, que el pipeline no debe alterar.
- **Ejemplo:** el lote del 12 trae 4 filas y 9 unidades. En el almacén, el día 12 debe sumar lo mismo.
- **Por qué se usan en equipos reales:** después de cada carga se comparan los totales de origen y destino. Así se detecta un lote perdido o cargado dos veces antes de que llegue a un reporte.

## Sintaxis nueva

**`FULL OUTER JOIN`** conserva las filas de **las dos** tablas:
- si una clave existe en ambas, las une;
- si solo existe en una, la otra parte queda en `NULL`.

`LEFT JOIN` (210) solo conserva todas las de la izquierda.

Para conciliar se necesita ver tres casos: lo que no cuadra, lo que está solo en la fuente y lo que está solo en el almacén. Por eso:
- la clave se muestra con `COALESCE(c.clave, a.clave)` (62), porque uno de los dos lados puede ser `NULL`;
- las cifras se comparan con `COALESCE(valor, 0)`, porque comparar contra `NULL` no da verdadero.

## Ejemplo ejecutable (otros datos)

Lecturas de sensores por día y sede. La tabla `control_demo` tiene los totales de la fuente y `almacen_demo` lo que se cargó. Ejecútalo en una pestaña de pgAdmin, en cualquier base:

```sql
CREATE TEMP TABLE control_demo (dia DATE, sede TEXT, lecturas INT);
INSERT INTO control_demo VALUES
    ('2026-03-01', 'norte', 3),
    ('2026-03-01', 'sur', 2),
    ('2026-03-02', 'norte', 4);

CREATE TEMP TABLE almacen_demo (dia DATE, sede TEXT, lecturas INT);
INSERT INTO almacen_demo VALUES
    ('2026-03-01', 'norte', 3),
    ('2026-03-01', 'sur', 1),
    ('2026-03-03', 'sur', 2);

-- Devuelve las claves cuyos totales no cuadran (debe dar 0 filas)
SELECT
    COALESCE(c.dia, a.dia)   AS dia,
    COALESCE(c.sede, a.sede) AS sede,
    c.lecturas AS en_fuente,
    a.lecturas AS en_almacen
FROM control_demo AS c
FULL OUTER JOIN almacen_demo AS a
    ON c.dia = a.dia AND c.sede = a.sede
WHERE COALESCE(c.lecturas, 0) <> COALESCE(a.lecturas, 0)
ORDER BY dia, sede;
```

Salida:

| dia | sede | en_fuente | en_almacen |
| --- | --- | --- | --- |
| 2026-03-01 | sur | 2 | 1 |
| 2026-03-02 | norte | 4 | NULL |
| 2026-03-03 | sur | NULL | 2 |

- La primera fila es una cifra que **no cuadra**.
- La segunda es un día de la fuente que **no se cargó**.
- La tercera está en el almacén pero **no viene de la fuente**.
- `norte` del 2026-03-01 cuadra, así que no aparece.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Script de totales de control | `Unidad 9/proyecto_6/` | `conciliar_fuente_230.py` |
| Seed de control (lo genera el script) | `ventas_analiticas/seeds/` | `p6_control_fuente.csv` |
| Prueba de conciliación | `ventas_analiticas/tests/` | `p6_conciliacion_fuente.sql` |
| Resultados anotados (base `northwind`) | `Unidad 9/proyecto_6/` | `229_consultas_pgadmin.sql`, sección nueva `-- 230 PARTE B` |

Recuerda que `{{ ref() }}` no funciona en pgAdmin. Si quieres ejecutar ahí la consulta de tu prueba, usa `dbt_diego_dev.nombre_tabla`.

**Paso 1. Totales de control desde los archivos originales.**
- Con `glob` y `sorted()`, como en el 229, recorre los `filas.json` de `datos/procesado`. **No leas `p6_pedidos.csv`:** el control tiene que venir de la fuente.
- Acumula en un diccionario cuya clave sea la tupla `(fecha_lote, origen)`. Para cada clave, cuenta las **filas** y suma las **unidades** (`cantidad`).
- Escribe `p6_control_fuente.csv` con `csv.DictWriter`:
  - columnas `fecha`, `origen`, `filas` y `unidades`;
  - una fila por clave, ordenadas por clave.
- Esperado, 4 filas:

| fecha | origen | filas | unidades |
| --- | --- | --- | --- |
| 2026-11-11 | api_pedidos | 3 | 7 |
| 2026-11-11 | archivo_sucursal | 2 | 4 |
| 2026-11-12 | api_pedidos | 2 | 3 |
| 2026-11-12 | archivo_sucursal | 2 | 6 |

**Paso 2. Prueba singular `p6_conciliacion_fuente.sql`.**
- En un CTE, agrupa `fct_ventas_p6` por `fecha` y `origen`, con `COUNT(*)` y `SUM(cantidad)`.
- Une ese CTE con `{{ ref('p6_control_fuente') }}` mediante `FULL OUTER JOIN` por `fecha` y `origen`.
- Devuelve las claves en las que **las filas o las unidades** no coinciden. Muestra los valores de los dos lados, como en el ejemplo.

**Paso 3. Construye, rompe a propósito y restaura.**
1. Construye todo, agregando el seed nuevo a la selección:

   ```powershell
   ..\.venv_dbt\Scripts\dbt.exe build --select +path:models/proyecto_6 p6_control_fuente
   ```

   Esperado: **`PASS=22`** (3 seeds, 6 modelos y 13 pruebas), con `ERROR=0`.
2. Provoca un **FAIL** de verdad.
   - En `p6_control_fuente.csv`, cambia las unidades de `2026-11-12,archivo_sucursal` de 6 a 7 y guarda.
   - Ejecuta:

     ```powershell
     ..\.venv_dbt\Scripts\dbt.exe build --select p6_control_fuente p6_conciliacion_fuente
     ```

   - Esperado: la prueba da **FAIL con 1 resultado**. Fíjate si aparece algún `SKIP`.
3. Restaura **volviendo a ejecutar tu script**, sin corregir el CSV a mano, y repite el comando del punto 1. Debe volver a `PASS=22`.

Anota los tres resúmenes de `dbt build` en `-- 230 PARTE B`.

## Preguntas de comprensión

1. ¿Por qué el script calcula los totales leyendo los `filas.json` y no `p6_pedidos.csv` ni `stg_p6_pedidos`? Si el script de exportación del 229 se hubiera saltado la carpeta del 12, ¿lo detectaría una conciliación contra `p6_pedidos.csv`?
2. En el ejemplo, ¿qué fila desaparecería si cambias `FULL OUTER JOIN` por `LEFT JOIN`, con `control_demo` a la izquierda? En tu proyecto, ¿qué falla real del pipeline representaría una fila que está solo en el almacén?
3. ¿Por qué la conciliación compara filas y unidades pero no `importe_bruto`? Y en el FAIL del paso 3, ¿hubo algún `SKIP`? ¿Por qué?

**Lo que repasas:**
- `glob` y `sorted` (229D);
- diccionarios y acumulación por clave;
- `csv.DictWriter`;
- seeds (229A);
- pruebas singulares (221);
- `WITH`, `GROUP BY` y `COALESCE` (62);
- conciliación (77, 126 y 196);
- `dbt build`, ERROR frente a FAIL y `SKIP` (230A).

---

# Parte C. Documentación reproducible

## La idea (una sola)

El almacén ya funciona y está probado, pero hoy solo tú sabes cómo se ejecuta y por qué está hecho así. La parte C lo deja **reproducible**: otra persona, o tú dentro de tres meses, debe poder leer un solo archivo, ejecutar los comandos en orden y obtener las mismas cifras.

No hay sintaxis nueva de SQL ni de Python. Reutilizas lo que ya hiciste y lo escribes en un `README.md`.

**Término: reproducible.**
- **Qué es:** un proyecto que se puede volver a ejecutar desde cero, con las instrucciones escritas, y produce los mismos resultados.
- **Ejemplo:** con tu README, alguien corre los dos scripts y un `dbt build --full-refresh`, y obtiene 9 filas, 20 unidades y 2017.00.
- **Por qué se usa en equipos reales:** quien revisa tu portafolio o hereda tu trabajo no puede preguntarte qué comando iba primero. Un proyecto que no se puede reproducir no se puede verificar.

## Ejemplo (otros datos)

Fragmento del README de un proyecto de sensores. Es Markdown, no se ejecuta; fíjate en el orden de las secciones:

````markdown
# Lecturas de sensores por sede

## Problema
Saber cuántas lecturas válidas llegan por día y sede, y detectar días sin datos.

## Cómo ejecutarlo
1. `python preparar_lecturas.py`: lee `datos/dia=*/lecturas.json` y escribe `seeds/lecturas.csv`.
2. `dbt build --select +path:models/sensores --full-refresh`

Resultado esperado: `PASS=12`; 3 lecturas el 2026-03-01 y 4 el 2026-03-02.

## Decisiones
- Grano: una fila por lectura (sensor + momento).

## Simplificaciones y limitaciones
- Las lecturas entran como seed, no desde una base de origen.

## Pruebas
- Unicidad del grano, relaciones con `dim_sede` y conciliación contra los JSON.
````

Cada sección contesta una pregunta del lector: qué resuelve, cómo lo corro, por qué está hecho así, qué no hace y cómo sé que está bien.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| README del proyecto | `Unidad 9/proyecto_6/` | `README.md` |
| Resultado de la reproducción | `Unidad 9/proyecto_6/` | `229_consultas_pgadmin.sql`, sección nueva `-- 230 PARTE C` |

**Paso 1. Escribe `README.md`** con estas secciones, en este orden y con tus palabras:
1. **Problema:** qué preguntas responde el almacén. Son tus tres fichas del 228.
2. **Datos de entrada:** los lotes de `datos/procesado/` y el catálogo.
3. **Cómo ejecutarlo:** los comandos en orden y desde qué carpeta se corre cada uno:
   - los dos scripts;
   - el `dbt build`;
   - qué se necesita antes: el entorno `.venv_dbt` y un perfil de dbt configurado. Explica que se necesita el perfil, **pero sin copiarlo**.
4. **Modelo:** el grano y su clave, la tabla de hechos y las tres dimensiones, y cómo se maneja la historia de precios (SCD 2).
5. **Decisiones:** por qué la clave del pedido incluye `origen`, por qué el join es por `producto_sk` y por qué el hecho es incremental.
6. **Simplificaciones y limitaciones.** Incluye por lo menos:
   - los pedidos entran como seed generado por script, no desde una base de origen;
   - el lote del 2026-11-12 lo preparó el docente para practicar;
   - `dim_fecha_p6` cubre solo noviembre de 2026 y no tiene nombre de mes;
   - las secciones 3.2 (historia) y 3.3 (trazabilidad) de `228_diseno.md` las redactó el docente.
7. **Pruebas y resultados:** qué revisa cada prueba, el `PASS=22` y las cifras finales (9 filas, 20 unidades, ingreso 2017.00).

**Paso 2. Reprodúcelo siguiendo tu propio README.** Ejecuta los comandos **tal como los escribiste**, en orden. Para el build, usa `--full-refresh`, que reconstruye todo desde cero:

```powershell
..\.venv_dbt\Scripts\dbt.exe build --select +path:models/proyecto_6 p6_control_fuente --full-refresh
```

- Esperado: `PASS=22`, y `fct_ventas_p6` con `SELECT 9`. Ya no dice `INSERT 0 4`, porque es una reconstrucción completa.
- Si un comando del README no funcionó tal como estaba escrito, corrige el README. Para eso sirve este paso.
- Anota el resumen en `-- 230 PARTE C`.

**Paso 3. Revisión de privacidad.** Antes de entregarlo, confirma que el README no tiene:
- contraseñas ni el contenido de `profiles.yml`;
- rutas personales como `C:\Users\...` (usa rutas relativas al proyecto);
- tu correo ni otros datos personales.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué el README da los comandos **en orden** y no solo una lista de archivos?
2. ¿Por qué conviene escribir las simplificaciones, como el seed o el lote preparado por el docente, en lugar de no mencionarlas?
3. ¿Por qué el README explica que hace falta un perfil de dbt, pero no incluye el tuyo?

**Lo que repasas:**
- fichas de métrica, grano y SCD 2 (228);
- seeds, lotes e incremental (229);
- pruebas y conciliación (230A y B);
- `--full-refresh` (224).
