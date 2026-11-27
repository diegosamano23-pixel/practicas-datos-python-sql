# Ejercicio 229. Proyecto 6: construcción

El 229 construye en dbt el diseño que aprobaste en el 228. Es un solo ejercicio, dividido en cuatro partes cortas que se entregan una por una:

| Parte | Qué se construye | Idea nueva |
| --- | --- | --- |
| **A** | **Cargar las dos fuentes en PostgreSQL** | **Seeds de dbt con tipos controlados** |
| B | Staging y dimensiones (`dim_producto` SCD 2, `dim_canal`, `dim_fecha`) | Calcular `valido_hasta` en dbt |
| C | `fct_ventas` con el vínculo temporal | Comprobar el ingreso contra la fuente |
| D | Segundo lote del 12 de noviembre | Carga incremental del proyecto |

Las partes B, C y D se explicarán cuando termines la anterior.

---

# Parte A. Cargar las fuentes

## La idea (una sola)

Tu almacén necesita dos fuentes **dentro de PostgreSQL**: los pedidos del Proyecto 5 y el catálogo de productos. Las dos son archivos pequeños. dbt puede cargar un CSV pequeño como tabla con un **seed**:

- Se guarda el CSV en la carpeta `seeds/` del proyecto dbt.
- `dbt seed` crea la tabla en tu esquema de desarrollo (`dbt_diego_dev`) y la llena con las filas del archivo.
- En los modelos se usa con `{{ ref('nombre_del_csv') }}`, igual que un modelo.

dbt **adivina** el tipo de cada columna a partir de los valores. Puede adivinar mal: en tu catálogo todos los precios terminan en `.00`, así que dbt crearía la columna `precio` como `integer`. Para fijar el tipo se usa `column_types`.

**Seed frente a source (217):**

| | Source | Seed |
| --- | --- | --- |
| Quién carga los datos | Otro proceso, fuera de dbt | dbt, con `dbt seed` |
| Dónde viven los datos | Ya están en la base | En un CSV dentro del proyecto, versionado con el código |
| Para qué se usa | Datos operativos que crecen | Datos pequeños y estables: catálogos, códigos, tablas de equivalencias |

**Por qué se usa en equipos reales:** un catálogo pequeño se guarda junto al código, así cualquiera puede revisar sus cambios y reconstruir la tabla. Los pedidos, en un equipo real, los cargaría el pipeline directamente en una tabla raw. Aquí se cargan como seed porque es un laboratorio pequeño; esa simplificación se documentará en el 230.

## Sintaxis nueva

**Python: `csv.DictWriter`** escribe una lista de diccionarios como filas de CSV.

```python
escritor = csv.DictWriter(archivo, fieldnames=["col1", "col2"])  # orden de las columnas
escritor.writeheader()       # escribe la fila de encabezados
escritor.writerows(filas)    # escribe una fila por diccionario
```

- El archivo se abre con `newline=""`. Sin eso, en Windows aparece una línea vacía entre filas.
- `Path.name` devuelve el último tramo de una ruta. Para `.../fecha=2026-10-05/prestamos.json`, `ruta.parent.name` es `"fecha=2026-10-05"`, y `.split("=")[1]` devuelve `"2026-10-05"`.

**dbt: seed y tipos**

```powershell
..\.venv_dbt\Scripts\dbt.exe seed --select nombre_del_csv
```

```yaml
# seeds/archivo_de_propiedades.yml
seeds:
  - name: nombre_del_csv          # sin la extensión .csv
    config:
      column_types:
        columna: numeric(10,2)    # tipo que se quiere en PostgreSQL
```

**SQL: ver los tipos de una tabla.** `information_schema.columns` es una vista del sistema con una fila por columna de cada tabla:

```sql
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'esquema' AND table_name = 'tabla'
ORDER BY ordinal_position;
```

## Ejemplo ejecutable (otros datos)

**1. Python.** Exporta un lote de préstamos a CSV, tomando la fecha del nombre de la carpeta. Funciona solo porque crea sus propios archivos en una carpeta temporal. Guárdalo en tu scratch o en cualquier carpeta y ejecútalo con `py -S`:

```python
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "fecha=2026-10-05" / "prestamos.json"
    ruta.parent.mkdir()
    ruta.write_text(json.dumps([{"prestamo_id": "L1", "dias": 7},
                                {"prestamo_id": "L2", "dias": 14}]), encoding="utf-8")

    filas = json.loads(ruta.read_text(encoding="utf-8"))
    fecha_lote = ruta.parent.name.split("=")[1]
    for fila in filas:
        fila["fecha_lote"] = fecha_lote

    salida = Path(carpeta) / "prestamos_seed.csv"
    with salida.open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=["prestamo_id", "dias", "fecha_lote"])
        escritor.writeheader()
        escritor.writerows(filas)

    print(ruta.parent.name)
    print(fecha_lote)
    print(salida.read_text(encoding="utf-8"))
```

Salida:

```text
fecha=2026-10-05
2026-10-05
prestamo_id,dias,fecha_lote
L1,7,2026-10-05
L2,14,2026-10-05
```

**2. dbt.** Un seed de multas de biblioteca.

1. Crea `ventas_analiticas/seeds/demo_multas_229.csv`:

   ```text
   tipo,multa
   retraso,10.00
   perdida,150.00
   ```

2. En PowerShell, desde la carpeta `ventas_analiticas`:

   ```powershell
   ..\.venv_dbt\Scripts\dbt.exe seed --select demo_multas_229
   ```

   El log muestra `OK loaded seed file dbt_diego_dev.demo_multas_229 ... [INSERT 2 ...]` y `Done. PASS=1`.

3. En pgAdmin, en la base **`northwind`**, revisa los tipos con la consulta de `information_schema.columns`, usando `'dbt_diego_dev'` y `'demo_multas_229'`. Verás `multa | integer`: dbt adivinó mal, porque todos los valores terminan en `.00`.

4. Crea `ventas_analiticas/seeds/demo_seeds_229.yml`:

   ```yaml
   seeds:
     - name: demo_multas_229
       config:
         column_types:
           multa: numeric(10,2)
   ```

   Ejecuta otra vez el seed, ahora con `--full-refresh`:

   ```powershell
   ..\.venv_dbt\Scripts\dbt.exe seed --select demo_multas_229 --full-refresh
   ```

   Ahora la consulta muestra `multa | numeric`. Sin `--full-refresh`, dbt conserva la tabla que ya existe: solo la vacía y vuelve a insertar las filas, así que el tipo no cambiaría. Para cambiar el tipo hay que volver a crear la tabla.

5. **Limpieza:** borra `demo_multas_229.csv` y `demo_seeds_229.yml`. En pgAdmin, ejecuta `DROP TABLE dbt_diego_dev.demo_multas_229;`.

## Tu práctica (3 pasos)

**Archivos de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Script de exportación | `Unidad 9/proyecto_6/` | `exportar_lote_229.py` |
| Seed de pedidos (lo crea tu script) | `ventas_analiticas/seeds/` | `p6_pedidos.csv` |
| Seed del catálogo (copia) | `ventas_analiticas/seeds/` | `p6_catalogo_productos.csv` |
| Tipos de los seeds | `ventas_analiticas/seeds/` | `p6_seeds.yml` |
| Consultas de pgAdmin (base `northwind`) | `Unidad 9/proyecto_6/` | `229_consultas_pgadmin.sql` |

Recuerda: `{{ ref() }}` no funciona en pgAdmin. Ahí se escribe el nombre real, `dbt_diego_dev.p6_pedidos`.

**Paso 1. Exporta el lote de pedidos con Python.** En `exportar_lote_229.py`:

1. Lee `Unidad 8/199_datos/procesado/fecha=2026-11-11/filas.json`.
2. Agrega a cada fila la columna `fecha_lote`, tomada del nombre de la carpeta del lote, no escrita a mano.
3. Escribe `ventas_analiticas/seeds/p6_pedidos.csv` con las columnas `origen, pedido_id, canal, producto_id, cantidad, fecha_lote`, en ese orden.

Pista: arma las rutas a partir de la ubicación del script, con `Path(__file__).resolve().parent`, como en el glosario («Ruta basada en el módulo»). Así el script funciona sin importar desde qué carpeta lo ejecutes. Ejecútalo desde la carpeta `Aprendizaje`:

```powershell
py -S ".\Python\Unidad 9\proyecto_6\exportar_lote_229.py"
```

Abre el CSV: debe tener un encabezado y **5 filas**, todas con `2026-11-11`.

**Paso 2. Carga los dos seeds con tipos controlados.**

1. Copia el catálogo. Desde la carpeta `Aprendizaje`:

   ```powershell
   Copy-Item ".\Python\Unidad 9\proyecto_6\datos\catalogo_productos.csv" ".\Python\Unidad 9\ventas_analiticas\seeds\p6_catalogo_productos.csv"
   ```

2. Crea `seeds/p6_seeds.yml` para que `precio` sea `numeric(10,2)`.
3. Desde `ventas_analiticas`, carga los dos:

   ```powershell
   ..\.venv_dbt\Scripts\dbt.exe seed --select p6_pedidos p6_catalogo_productos
   ```

   Esperado: dos líneas `OK loaded seed file`, cada una con `INSERT 5`, y `Done. PASS=2`.

**Paso 3. Comprueba en pgAdmin.** En la base `northwind`, guarda las consultas en `229_consultas_pgadmin.sql`:

1. Tipos de las dos tablas, con `information_schema.columns`. Esperado:
   - `cantidad` es `integer` y `fecha_lote` es `date`;
   - `precio` es `numeric` y `valido_desde` es `date`.
2. `p6_pedidos`: 5 filas, `SUM(cantidad)` = 11 y una sola `fecha_lote`.
3. `p6_catalogo_productos`: 5 filas, 4 productos distintos y `SUM(precio)` = 517.00.
4. Ejecuta **otra vez** el mismo `dbt seed` y repite los conteos. ¿Siguen siendo 5 filas en cada tabla?

## Preguntas de comprensión

1. ¿Por qué `fecha_lote` se toma del nombre de la carpeta y no se escribe a mano en el script?
2. ¿Por qué el catálogo es un buen candidato para seed, y los pedidos, en un equipo real, no?
3. Al ejecutar `dbt seed` dos veces, ¿se duplicaron las filas? ¿Qué te dice eso sobre cómo carga dbt un seed?

**Lo que repasas:** JSON y CSV en Python (Unidades 2 y 8), rutas con `pathlib` (Unidad 8), particiones por fecha (188), repetición sin duplicados (190), `ref()` y esquemas de dbt (217), tipos `NUMERIC` y `DATE`, y el diseño del 228.

---

# Parte B. Staging y dimensiones

## La idea (una sola)

En el 213A escribiste `valido_hasta` a mano para cada versión. En un almacén real no se escribe: se **calcula** a partir de las fechas de inicio. La función de ventana `LEAD` toma un valor de la **fila siguiente** dentro de un grupo ordenado:

- Agrupas por producto (`PARTITION BY producto_id`) y ordenas por fecha (`ORDER BY valido_desde`).
- Para cada versión, `LEAD(valido_desde)` es la fecha de inicio de la versión siguiente: justo el `valido_hasta` que buscas.
- La última versión no tiene siguiente, y `LEAD` devuelve `NULL`. Con `COALESCE(..., DATE '9999-12-31')` se convierte en la fecha abierta del 213A.

Ya conoces `OVER (PARTITION BY ... ORDER BY ...)` por `ROW_NUMBER` (ejercicio 69). `LEAD` usa la misma ventana; solo cambia lo que calcula.

**Por qué se usa en equipos reales:** si se agrega una versión nueva al catálogo, el `valido_hasta` de la anterior se corrige solo al reconstruir la dimensión. Nadie tiene que acordarse de editarlo, y no quedan huecos ni traslapes.

**La clave sustituta debe ser estable.** Tu diseño dice que `producto_sk` identifica cada versión. Si la numeras con `ROW_NUMBER()`, los números se recorren cuando aparece una versión nueva. Las ventas ya cargadas en la parte D quedarían apuntando a otra versión. Por eso la clave se arma con los **datos que identifican la versión**: el producto y su fecha de inicio.

## Sintaxis nueva

```sql
LEAD(columna) OVER (PARTITION BY grupo ORDER BY orden)   -- valor de la fila siguiente del grupo
COALESCE(valor, DATE '9999-12-31')                        -- reemplaza NULL (repaso del 209)
texto || '|' || fecha::text                               -- une textos para formar una clave
```

**Seleccionar por carpeta en dbt.** Si guardas los modelos en una subcarpeta, `--select path:models/carpeta` ejecuta todos los modelos de esa carpeta.

## Ejemplo ejecutable (otros datos)

Tarifas de una biblioteca, cuya cuota cambia con el tiempo. Ejecútalo en una pestaña de pgAdmin, en cualquier base:

```sql
CREATE TEMP TABLE tarifas_demo (plan TEXT, cuota NUMERIC(10, 2), valido_desde DATE);
INSERT INTO tarifas_demo VALUES
    ('basico', 100.00, '2026-01-01'),
    ('basico', 120.00, '2026-06-01'),
    ('premium', 250.00, '2026-01-01');

SELECT plan || '|' || valido_desde::text AS tarifa_sk,
       plan,
       cuota,
       valido_desde,
       LEAD(valido_desde) OVER (PARTITION BY plan ORDER BY valido_desde) AS siguiente_desde,
       COALESCE(LEAD(valido_desde) OVER (PARTITION BY plan ORDER BY valido_desde),
                DATE '9999-12-31') AS valido_hasta
FROM tarifas_demo
ORDER BY plan, valido_desde;
```

Resultado:

| tarifa_sk | plan | cuota | valido_desde | siguiente_desde | valido_hasta |
| --- | --- | --- | --- | --- | --- |
| basico\|2026-01-01 | basico | 100.00 | 2026-01-01 | 2026-06-01 | 2026-06-01 |
| basico\|2026-06-01 | basico | 120.00 | 2026-06-01 | NULL | 9999-12-31 |
| premium\|2026-01-01 | premium | 250.00 | 2026-01-01 | NULL | 9999-12-31 |

Para ver por qué hace falta `PARTITION BY`, quítalo de la columna `siguiente_desde` y vuelve a ejecutar. `LEAD` toma entonces la fila siguiente de **toda** la tabla, sin importar el plan, y un plan recibe la fecha de otro.

## Tu práctica (3 pasos)

**Archivos de este ejercicio** (los modelos van en una carpeta nueva `models/proyecto_6/`):

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Staging de pedidos | `ventas_analiticas/models/proyecto_6/` | `stg_p6_pedidos.sql` |
| Staging del catálogo | `ventas_analiticas/models/proyecto_6/` | `stg_p6_catalogo.sql` |
| Dimensión de producto (SCD 2) | `ventas_analiticas/models/proyecto_6/` | `dim_producto_p6.sql` |
| Dimensión de canal | `ventas_analiticas/models/proyecto_6/` | `dim_canal_p6.sql` |
| Dimensión de fecha | `ventas_analiticas/models/proyecto_6/` | `dim_fecha_p6.sql` |
| Consultas de pgAdmin (base `northwind`) | `Unidad 9/proyecto_6/` | `229_consultas_pgadmin.sql` (agrega una sección `-- FASE B`) |

**Paso 1. Staging.**
- `stg_p6_pedidos` lee el seed de pedidos con `{{ ref() }}` y renombra `fecha_lote` como `fecha`, igual que en tu diseño.
- `stg_p6_catalogo` lee el seed del catálogo con sus cinco columnas.
- Los dos se quedan como vista, que es el valor por omisión (218).

**Paso 2. `dim_producto_p6`** con `config(materialized='table')`. A partir de `stg_p6_catalogo`, debe tener las columnas de tu diseño:
- `producto_sk`, estable, armada con el producto y su `valido_desde`;
- `producto_id`, `nombre`, `categoria`, `precio` y `valido_desde`;
- `valido_hasta`, calculada con `LEAD` y `COALESCE`;
- `es_actual`, verdadera cuando `valido_hasta` es `9999-12-31`.

**Paso 3. Las otras dos dimensiones** (repaso), las dos como `table`:
- `dim_canal_p6`: los canales distintos de `stg_p6_pedidos` (219).
- `dim_fecha_p6`: un calendario del 2026-11-01 al 2026-11-30 con `generate_series`, con las columnas de tu 209A (`fecha`, `anio`, `mes`, `dia`, `dia_semana`).
  - Si alguna columna de tu diseño no la construyes, como `nombre_mes`, anótala para corregir el diseño en el 230.

Ejecuta todos los modelos de la carpeta, desde `ventas_analiticas`:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select path:models/proyecto_6
```

Esperado: `Done. PASS=5`.

**Comprueba en pgAdmin** (base `northwind`, sección `-- FASE B` de tu archivo de consultas):

1. `dim_producto_p6` tiene 5 filas, 5 `producto_sk` distintas y 4 con `es_actual` verdadero.
2. Las dos versiones de A1 son:
   - 35.00, de 2026-11-01 a 2026-11-12, con `es_actual` falso;
   - 40.00, de 2026-11-12 a 9999-12-31, con `es_actual` verdadero.
3. **Sin traslapes:** para la fecha `2026-11-12`, cuenta por producto cuántas versiones cumplen `fecha >= valido_desde AND fecha < valido_hasta`, con `HAVING COUNT(*) <> 1` (213B). Esperado: 0 filas.
4. `dim_canal_p6` tiene 3 filas y `dim_fecha_p6` tiene 30.

## Preguntas de comprensión

1. ¿Qué hace `PARTITION BY producto_id` dentro del `LEAD`? ¿Qué le pasaría al `valido_hasta` de A1 sin él?
2. ¿Por qué `producto_sk` no debe salir de `ROW_NUMBER()` en este proyecto?
3. Repite la comprobación 3 cambiando `<` por `<=`. ¿Qué resultado obtienes y por qué?

**Lo que repasas:** funciones de ventana (69), `COALESCE` y `generate_series` (209), SCD 2 y vínculo temporal (213), staging (218), `DISTINCT` (219), `ref()` y materializaciones (217 y 223), y tu diseño del 228.

---

# Parte C. Tabla de hechos

## La idea (una sola)

Ya tienes las piezas: los pedidos en staging y la dimensión de producto con vigencias. La tabla de hechos los une con el **vínculo temporal** del 213B: cada línea de pedido busca la versión de su producto vigente en la fecha del pedido.

La idea nueva es **comprobar que el join no pierde ni multiplica filas**. Tu grano dice «una fila por línea de pedido», así que la tabla de hechos debe tener **exactamente** las mismas filas que el staging:

- **Más filas que la fuente:** fanout (210). Por ejemplo, dos versiones vigentes el mismo día.
- **Menos filas que la fuente:** con `INNER JOIN`, una línea sin versión vigente desaparece **sin avisar**.
- **Por eso se usa `LEFT JOIN`** y después se cuentan las filas con `producto_sk` nulo. La línea problemática queda a la vista en lugar de perderse.

**Por qué se usa en equipos reales:** un join que pierde o duplica filas no marca error; la consulta corre bien y el reporte sale con cifras equivocadas. Contar antes y después es la forma más barata de detectarlo.

## Ejemplo ejecutable (otros datos)

Visitas de socios con la tarifa vigente en su fecha. En una pestaña de pgAdmin, en cualquier base:

```sql
CREATE TEMP TABLE tarifas_demo (plan TEXT, cuota NUMERIC(10, 2), valido_desde DATE);
INSERT INTO tarifas_demo VALUES
    ('basico', 100.00, '2026-01-01'), ('basico', 120.00, '2026-06-01'), ('premium', 250.00, '2026-01-01');

CREATE TEMP TABLE dim_tarifa_demo AS
SELECT plan || '|' || valido_desde::text AS tarifa_sk, plan, cuota, valido_desde,
       COALESCE(LEAD(valido_desde) OVER (PARTITION BY plan ORDER BY valido_desde),
                DATE '9999-12-31') AS valido_hasta
FROM tarifas_demo;

CREATE TEMP TABLE visitas_demo (visita_id INTEGER, plan TEXT, fecha DATE);
INSERT INTO visitas_demo VALUES
    (1, 'basico', '2026-03-10'), (2, 'basico', '2026-07-01'),
    (3, 'premium', '2026-02-01'), (4, 'basico', '2025-12-31');

SELECT v.visita_id, v.plan, v.fecha, t.tarifa_sk, t.cuota
FROM visitas_demo AS v
LEFT JOIN dim_tarifa_demo AS t
    ON t.plan = v.plan
   AND v.fecha >= t.valido_desde
   AND v.fecha < t.valido_hasta
ORDER BY v.visita_id;
```

| visita_id | plan | fecha | tarifa_sk | cuota |
| --- | --- | --- | --- | --- |
| 1 | basico | 2026-03-10 | basico\|2026-01-01 | 100.00 |
| 2 | basico | 2026-07-01 | basico\|2026-06-01 | 120.00 |
| 3 | premium | 2026-02-01 | premium\|2026-01-01 | 250.00 |
| 4 | basico | 2025-12-31 | NULL | NULL |

- La visita 4 es anterior a cualquier tarifa: queda con `NULL`, a la vista.
- Si cambias `LEFT JOIN` por `INNER JOIN`, la consulta devuelve **3** filas y la visita 4 desaparece sin ningún error.
- Las comprobaciones son: 4 filas en `visitas_demo`, 4 filas en el resultado, y cuántas tienen `tarifa_sk IS NULL`.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tabla de hechos | `ventas_analiticas/models/proyecto_6/` | `fct_ventas_p6.sql` |
| Consultas de pgAdmin (base `northwind`) | `Unidad 9/proyecto_6/` | `229_consultas_pgadmin.sql`, en una sección nueva `-- FASE C` |

**Paso 1. `fct_ventas_p6`**, con `config(materialized='table')`. En la parte D se volverá incremental.
- Une `stg_p6_pedidos` con `dim_producto_p6` usando `LEFT JOIN` y el vínculo temporal.
- Debe tener las columnas de tu diseño: `origen`, `pedido_id`, `producto_id`, `producto_sk`, `canal`, `fecha`, `cantidad`, `precio_unitario` (el precio de la versión) e `importe_bruto` (`cantidad * precio_unitario`).
- Ejecuta `..\.venv_dbt\Scripts\dbt.exe run --select fct_ventas_p6`. Esperado: `SELECT 5`.

**Paso 2. Comprueba que el join no perdió ni multiplicó filas** (`-- FASE C`):
1. Filas de `stg_p6_pedidos` y filas de `fct_ventas_p6`: las dos deben dar 5.
2. Filas de `fct_ventas_p6` con `producto_sk IS NULL`: 0.
3. `SUM(cantidad)` en las dos tablas: 11 y 11.
4. `SUM(importe_bruto)`: 1657.00, el ingreso del lote calculado en el 228.

**Paso 3. Contesta las preguntas de la dueña** con consultas sobre la estrella:
- a) Unidades por producto y por canal.
- b) Ingreso bruto por día y por categoría: une `fct_ventas_p6` con `dim_producto_p6` por `producto_sk`. Esperado: Electrónica 540.00, Escritura 12.00, Mochilas 1000.00 y Papelería 105.00, todas el 2026-11-11.
- c) Pedidos y ticket promedio por canal, con `COUNT(DISTINCT (origen, pedido_id))`. Esperado:

| canal | ingreso | pedidos | ticket |
| --- | --- | --- | --- |
| sin_canal | 1000.00 | 1 | 1000.00 |
| tienda | 540.00 | 1 | 540.00 |
| web | 117.00 | 2 | 58.50 |

## Preguntas de comprensión

1. ¿Por qué el hecho se une con la dimensión mediante `LEFT JOIN` y no `INNER JOIN`?
2. Si `fct_ventas_p6` tuviera 6 filas en lugar de 5, ¿qué problema indicaría y dónde lo buscarías?
3. En la consulta b), ¿por qué se une con `dim_producto_p6` por `producto_sk` y no por `producto_id`? ¿Cuánto daría Papelería si lo hicieras por `producto_id`?

**Lo que repasas:** fanout (210), fichas y denominadores (211), vínculo temporal (213B), mart de hechos y dimensiones (219), `COUNT(DISTINCT)` y `GROUP BY`, y tu diseño del 228.

---

# Parte D. Segundo lote y carga incremental

## La idea (una sola)

Llegó el lote del **12 de noviembre**. Hasta ahora tu script lee una sola carpeta escrita a mano (`fecha=2026-11-11`). Si cada lote nuevo obliga a editar el código, el pipeline no escala.

La idea nueva es **descubrir los lotes en lugar de escribirlos**: el script busca todas las carpetas `fecha=*` que existan, las ordena y junta sus filas. Cuando llegue el lote del 13, se ejecuta lo mismo sin cambiar el código.

Del lado de dbt **no hay idea nueva**: reutilizas el modelo incremental del 224. Lo único distinto es que la clave única de tu grano tiene tres columnas, así que `unique_key` recibe una **lista**.

**Por qué se usa en equipos reales:** los datos llegan particionados por fecha (188). Un proceso que descubre las particiones se puede programar para que corra solo cada día. Uno con la ruta fija necesita que alguien lo edite cada mañana, y el día que se olvide se cargará el lote viejo otra vez.

**Datos que preparó el docente:** para que el proyecto no dependa de la carpeta de la Unidad 8, los dos lotes están ahora dentro del proyecto:

```text
proyecto_6/datos/procesado/
├── fecha=2026-11-11/filas.json   (copia idéntica de la salida de tu Proyecto 5)
└── fecha=2026-11-12/filas.json   (lote nuevo, 4 filas)
```

El lote nuevo trae dos casos a propósito:
- A1 se vende el 12 de noviembre, cuando su precio ya es 40.00.
- `archivo_sucursal` tiene un pedido **P101**, el mismo número que un pedido de `api_pedidos`.

## Sintaxis nueva

**Python: `Path.glob(patron)`** busca dentro de una carpeta las rutas que coinciden con un patrón. `*` significa «cualquier texto». Devuelve un **generador** de objetos `Path`, que se recorre con `for`. No garantiza ningún orden, así que se envuelve en `sorted()`, que devuelve una lista ordenada.

```python
from pathlib import Path
rutas = sorted(Path("raiz").glob("dia=*/lecturas.json"))
# rutas -> [Path('raiz/dia=2026-03-01/lecturas.json'), Path('raiz/dia=2026-03-02/lecturas.json')]
```

`glob` es parte de `pathlib`, de la biblioteca estándar: no hay que instalar nada.

`lista.extend(otra)` agrega todos los elementos de `otra` al final de `lista`. Con `append` se agregaría la lista entera como un solo elemento.

**dbt: `unique_key` con varias columnas.** Fragmento con otros datos (no se ejecuta solo):

```sql
{{ config(materialized='incremental',
          unique_key=['sede', 'prestamo_id', 'libro_id'],
          incremental_strategy='delete+insert') }}
```

Con `delete+insert`, dbt borra en la tabla las filas cuya combinación de las tres columnas aparece en el lote y luego inserta el lote.

## Ejemplo ejecutable (otros datos)

Lecturas de sensores particionadas por día. El ejemplo crea sus carpetas en una carpeta temporal, que se borra al terminar. Ejecútalo con el Python de tu entorno:

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmp:
    raiz = Path(tmp)
    # Preparación: dos carpetas de partición, creadas a propósito en desorden
    datos = {
        "2026-03-02": [{"sensor": "S1", "grados": 21}],
        "2026-03-01": [{"sensor": "S1", "grados": 19}, {"sensor": "S2", "grados": 20}],
    }
    for dia, filas in datos.items():
        carpeta = raiz / f"dia={dia}"
        carpeta.mkdir()
        (carpeta / "lecturas.json").write_text(json.dumps(filas), encoding="utf-8")

    # Lo nuevo: glob encuentra todas las particiones; sorted fija el orden
    todas = []
    for ruta in sorted(raiz.glob("dia=*/lecturas.json")):
        dia = ruta.parent.name.split("=")[1]
        filas = json.loads(ruta.read_text(encoding="utf-8"))
        print(f"{dia}: {len(filas)} fila(s)")
        for fila in filas:
            fila["dia"] = dia
        todas.extend(filas)

    print(f"Total: {len(todas)} filas")
    print(todas[0])
```

Salida:

```text
2026-03-01: 2 fila(s)
2026-03-02: 1 fila(s)
Total: 3 filas
{'sensor': 'S1', 'grados': 19, 'dia': '2026-03-01'}
```

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Script de exportación | `Unidad 9/proyecto_6/` | `exportar_lote_229.py` (el tuyo, modificado) |
| Tabla de hechos | `ventas_analiticas/models/proyecto_6/` | `fct_ventas_p6.sql` (el tuyo, modificado) |
| Consultas de pgAdmin (base `northwind`) | `Unidad 9/proyecto_6/` | `229_consultas_pgadmin.sql`, sección nueva `-- FASE D` |

Recuerda que `{{ ref() }}` no funciona en pgAdmin: ahí se escribe `dbt_diego_dev.nombre_tabla`.

**Paso 1. El script descubre los lotes.**
- Cambia la ruta fija por `glob` sobre `base_dir / "datos" / "procesado"`, con el patrón de las carpetas `fecha=*` y su `filas.json`, ordenado con `sorted()`.
- Para cada ruta:
  - saca `fecha_lote` del nombre de la carpeta, como ya lo haces;
  - agrégalo a cada fila;
  - junta todas las filas en una lista;
  - imprime cuántas filas trae ese lote.
- Escribe **todas** las filas en `p6_pedidos.csv`, con las mismas columnas de ahora.
- Quita el `import` de `TemporaryDirectory`, que tu script no usa.
- Ejecútalo y después `..\.venv_dbt\Scripts\dbt.exe seed --select p6_pedidos`.
- Esperado:
  - en la terminal, `2026-11-11: 5` y `2026-11-12: 4`;
  - en pgAdmin, sobre `p6_pedidos`, **9 filas, 20 unidades y 2 fechas**.

**Paso 2. `fct_ventas_p6` incremental.**
- Cambia el `config` a `incremental`, con `delete+insert` y `unique_key` con las tres columnas de tu grano.
- Agrega el filtro `is_incremental()` por `fecha`, con la ventana del 224: `>=` la fecha máxima ya cargada.
- Ejecuta `..\.venv_dbt\Scripts\dbt.exe run --select fct_ventas_p6` **sin** `--full-refresh`. La tabla ya existe con las 5 filas del 11, así que esta ejecución ya es incremental.
- Busca en `logs/dbt.log` cuántas filas insertó el lote.
- En pgAdmin:
  - `fct_ventas_p6` debe tener **9 filas, 0 `producto_sk` nulos, 20 unidades e ingreso 2017.00**;
  - las 4 filas de A1 deben tener 35.00 el 2026-11-11 y 40.00 el 2026-11-12.

**Paso 3. Compara con una reconstrucción completa**, como en el 224.
- Ejecuta el mismo comando con `--full-refresh` y repite filas, unidades e ingreso. Debe dar lo mismo: **9 | 20 | 2017.00**.
- Repite las consultas b) y c) de la FASE C. Esperado:

| fecha | categoria | ingreso_bruto |
| --- | --- | --- |
| 2026-11-11 | Electrónica | 540.00 |
| 2026-11-11 | Escritura | 12.00 |
| 2026-11-11 | Mochilas | 1000.00 |
| 2026-11-11 | Papelería | 105.00 |
| 2026-11-12 | Electrónica | 180.00 |
| 2026-11-12 | Escritura | 60.00 |
| 2026-11-12 | Papelería | 120.00 |

| canal | ingreso | pedidos | ticket |
| --- | --- | --- | --- |
| sin_canal | 1000.00 | 1 | 1000.00 |
| tienda | 640.00 | 3 | 213.33 |
| web | 377.00 | 3 | 125.67 |

Anota los resultados como comentarios en `-- FASE D`.

## Preguntas de comprensión

1. En el paso 2, ¿cuántas filas procesó el lote incremental según el log, y por qué no fueron solo las 4 del 12 de noviembre?
2. ¿Cuántos pedidos hay en total si los cuentas con `COUNT(DISTINCT (origen, pedido_id))` y cuántos con `COUNT(DISTINCT pedido_id)`? ¿Cuál es el correcto y qué decisión del 228 lo explica?
3. Si mañana llega la carpeta `fecha=2026-11-13`, ¿qué tendrías que cambiar en el script y en el modelo para cargarla? ¿Por qué el script usa `sorted()` en lugar del orden en que `glob` devuelve las rutas?

**Lo que repasas:** particiones por fecha (188), carga incremental (193), seeds (229A), modelo incremental y ventana de reproceso (224), comparación con `--full-refresh` (224), clave del grano y conteo de pedidos (228), vínculo temporal (213B), y `json`, `pathlib` y `csv.DictWriter`.
