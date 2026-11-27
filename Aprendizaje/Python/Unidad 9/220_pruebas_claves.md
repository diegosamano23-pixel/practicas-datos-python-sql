# Ejercicio 220. Pruebas de claves

## La idea (una sola)

En el 219 comprobaste a mano, en pgAdmin, que no hubiera productos con dos categorías. dbt puede hacer esas comprobaciones **automáticamente cada vez que se lo pidas**: se llaman **pruebas** (*tests*).

Una prueba de dbt es una consulta que **busca filas con problemas**:

- Si devuelve **0 filas**, la prueba **pasa** (`PASS`).
- Si devuelve alguna, **falla** (`FAIL`) y te dice cuántas encontró.

Hoy usarás tres pruebas que ya vienen en dbt:

| Prueba | Qué comprueba | Qué problema evita |
| --- | --- | --- |
| `unique` | Que ningún valor de la columna se repita | Una dimensión con dos filas por producto (fanout, 210) |
| `not_null` | Que la columna no tenga vacíos | Hechos que no se pueden identificar ni unir |
| `relationships` | Que cada valor exista en otra tabla | Ventas de un producto que no está en la dimensión (207) |

**Por qué se usa en equipos reales:** los datos cambian todos los días. Una prueba que falla avisa del problema **antes** de que alguien vea un reporte con importes duplicados.

## Sintaxis nueva

Las pruebas se escriben en un archivo **YAML** dentro de `models/`, debajo de cada columna:

```yaml
version: 2

models:
  - name: nombre_del_modelo
    columns:
      - name: columna_clave
        data_tests:
          - unique
          - not_null
      - name: columna_que_apunta_a_otra_tabla
        data_tests:
          - relationships:
              arguments:
                to: ref('otro_modelo')
                field: columna_en_el_otro_modelo
```

- La **sangría** importa en YAML: usa espacios, nunca tabuladores.
- `arguments:` agrupa los datos que necesita `relationships`. Es la forma recomendada en las versiones recientes de dbt.

Para ejecutarlas, desde `ventas_analiticas`:

```powershell
..\.venv_dbt\Scripts\dbt.exe test --select dim_producto_219 fct_ventas_219
```

## Ejemplo ejecutable: qué consulta hace cada prueba

Así se ve por dentro lo que dbt revisa, con otros datos. Ejecútalo en pgAdmin, en una pestaña nueva de cualquier base:

```sql
CREATE TEMP TABLE dim_genero_demo (genero_id TEXT, nombre TEXT);
INSERT INTO dim_genero_demo VALUES ('G1', 'novela'), ('G2', 'ciencia'), ('G2', 'ciencia');

CREATE TEMP TABLE prestamos_test_demo (prestamo_id INTEGER, genero_id TEXT);
INSERT INTO prestamos_test_demo VALUES (1, 'G1'), (2, 'G3'), (3, NULL);

-- unique en dim_genero_demo.genero_id: valores repetidos
SELECT genero_id, COUNT(*) AS veces
FROM dim_genero_demo
GROUP BY genero_id
HAVING COUNT(*) > 1;

-- not_null en prestamos_test_demo.genero_id: vacíos
SELECT *
FROM prestamos_test_demo
WHERE genero_id IS NULL;

-- relationships: préstamos cuyo género no existe en la dimensión
SELECT p.*
FROM prestamos_test_demo AS p
LEFT JOIN dim_genero_demo AS d ON p.genero_id = d.genero_id
WHERE p.genero_id IS NOT NULL
  AND d.genero_id IS NULL;
```

Resultados:

- `unique` encuentra `G2 | 2`: **falla**.
- `not_null` encuentra el préstamo 3: **falla**.
- `relationships` encuentra el préstamo 2 (`G3`): **falla**.

Las tres devuelven filas, así que las tres fallarían. Con datos limpios devolverían 0 filas y pasarían. dbt escribe estas consultas por ti a partir del YAML.

## Tu práctica (3 pasos)

**Archivos de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Pruebas (las ejecuta dbt) | `Unidad 9/ventas_analiticas/models/` | `pruebas_219.yml` |
| Consultas de pgAdmin | `Unidad 9/` | `220_consultas_pgadmin.sql` |

Las consultas de pgAdmin se ejecutan con el Query Tool abierto en la base **`northwind`**, donde están tu fuente y tus modelos.

**Paso 1. Escribe las pruebas.** Crea `models/pruebas_219.yml` con estas 6 pruebas:

| Modelo | Columna | Pruebas |
| --- | --- | --- |
| `dim_producto_219` | `producto_id` | `unique`, `not_null` |
| `fct_ventas_219` | `fila_id` | `unique`, `not_null` |
| `fct_ventas_219` | `producto_id` | `not_null`, `relationships` hacia `dim_producto_219.producto_id` |

Ejecuta `dbt test` con el comando de arriba. Esperado al final: **`PASS=6`**.

**Paso 2. Provoca una falla.** En `220_consultas_pgadmin.sql`, escribe y ejecuta en pgAdmin un `INSERT` en `raw_dbt_diego.ventas_fuente_217` con esta línea:

| fila_id | fecha_texto | producto_id_texto | categoria_texto | cantidad_texto | precio_texto |
| --- | --- | --- | --- | --- | --- |
| F05 | 2026-09-03 | P01 | oficina | 1 | 10.00 |

P01 ya existe como papelería; esta línea lo pone también como oficina. Como tus modelos son vistas, no necesitas `dbt run`: vuelve a ejecutar `dbt test`. Esperado: una prueba con **FAIL 1** y, en el resumen final, **`PASS=5`** y **`ERROR=1`** (dbt cuenta en `ERROR` las pruebas que fallan). Anota qué prueba falló.

**Paso 3. Repara y confirma.** En el mismo archivo de pgAdmin, agrega y ejecuta un `DELETE` que quite solo la fila `F05`. Ejecuta `dbt test` una vez más. Esperado: **`PASS=6`**.

## Preguntas de comprensión

1. ¿Qué hace dbt cuando ejecuta la prueba `unique` y cómo decide si pasa o falla?
2. En el paso 2, ¿qué prueba falló y por qué la de `fila_id` siguió pasando?
3. Si esa falla no se hubiera detectado, ¿qué le pasaría al importe de P01 en el reporte por categoría del 219?

**Lo que repasas:** `HAVING` (205), `REFERENCES` (207), fanout (210), comprobación de categorías (219) y `ref()` (217).
