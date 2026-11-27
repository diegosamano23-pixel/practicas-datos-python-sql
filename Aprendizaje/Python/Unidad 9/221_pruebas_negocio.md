# Ejercicio 221. Pruebas de negocio

## La idea (una sola)

En el 220 usaste pruebas que ya trae dbt (`unique`, `not_null`, `relationships`). Revisan la **estructura**: claves repetidas, vacíos y relaciones. Pero hay reglas que solo conoce el negocio, por ejemplo:

- Una línea de venta no puede tener cantidad 0 o negativa.
- El importe debe ser cantidad × precio.

Para esas reglas escribes **tu propia prueba**: un archivo `.sql` en la carpeta `tests/` con un `SELECT` que **devuelva las filas que rompen la regla**. Funciona igual que en el 220: si devuelve **0 filas**, pasa; si devuelve alguna, falla. A este tipo se le llama **prueba singular**, porque se escribe para un caso específico.

**Por qué se usa en equipos reales:** un dato puede tener la estructura correcta y aun así ser absurdo, como una venta de 0 unidades. Las reglas de negocio escritas como pruebas se revisan solas en cada ejecución.

## Sintaxis nueva

Un archivo en `tests/` con un solo `SELECT`, que usa `ref()` como un modelo:

```sql
-- tests/prueba_dias_positivos.sql
-- Regla: todo préstamo dura al menos un día
SELECT prestamo_id, dias
FROM {{ ref('fct_prestamos') }}
WHERE dias <= 0
```

- El `WHERE` describe **lo que está mal**, no lo que está bien.
- Igual que en los modelos: sin `CREATE` y sin punto y coma final.
- El nombre de la prueba es el nombre del archivo. Para ejecutar solo esas pruebas:

```powershell
..\.venv_dbt\Scripts\dbt.exe test --select prueba_dias_positivos
```

Un detalle de la salida: cuando una prueba falla, su línea dice `FAIL`, pero el resumen final la cuenta en `ERROR` (en tu 220 salió `PASS=5 ... ERROR=1`).

## Ejemplo ejecutable: las reglas como consultas

Con otros datos. Ejecútalo en pgAdmin, en una pestaña nueva de cualquier base:

```sql
CREATE TEMP TABLE prestamos_regla_demo (
    prestamo_id INTEGER PRIMARY KEY,
    dias INTEGER NOT NULL,
    tarifa_dia NUMERIC(10, 2) NOT NULL,
    total NUMERIC(10, 2) NOT NULL
);

INSERT INTO prestamos_regla_demo VALUES
    (1, 7, 2.00, 14.00),
    (2, 0, 2.00, 0.00),
    (3, 5, 2.00, 12.00);

-- Regla 1: al menos un día. Devuelve lo que la rompe
SELECT prestamo_id, dias
FROM prestamos_regla_demo
WHERE dias <= 0;

-- Regla 2: total = días × tarifa. Devuelve lo que la rompe
SELECT prestamo_id, dias * tarifa_dia AS esperado, total
FROM prestamos_regla_demo
WHERE total <> dias * tarifa_dia;
```

Resultados:

- Regla 1: el préstamo **2** (0 días).
- Regla 2: el préstamo **3** (esperado 10.00, registrado 12.00).

El préstamo 2 **no** aparece en la regla 2, porque 0 × 2.00 = 0.00 cuadra. Por eso cada regla va en su propia prueba: cada una detecta un problema distinto.

## Tu práctica (3 pasos)

**Archivos de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Prueba de cantidad (la ejecuta dbt) | `Unidad 9/ventas_analiticas/tests/` | `prueba_cantidad_positiva_219.sql` |
| Prueba de importe (la ejecuta dbt) | `Unidad 9/ventas_analiticas/tests/` | `prueba_importe_cuadra_219.sql` |
| Consultas de pgAdmin | `Unidad 9/` | `221_consultas_pgadmin.sql` |

La carpeta `tests/` ya existe en tu proyecto; la creó `dbt init`. Las consultas de pgAdmin van en la base **`northwind`**.

**Paso 1. Escribe las dos pruebas.** Sobre `fct_ventas_219`:

1. `prueba_cantidad_positiva_219.sql`: devuelve las líneas con `cantidad` menor o igual a 0.
2. `prueba_importe_cuadra_219.sql`: devuelve las líneas donde `importe` no es igual a `cantidad * precio_unitario`.

Escribe arriba de cada una, en un comentario, la regla que comprueba. Ejecuta:

```powershell
..\.venv_dbt\Scripts\dbt.exe test --select prueba_cantidad_positiva_219 prueba_importe_cuadra_219
```

Esperado: **`PASS=2`**.

**Paso 2. Provoca una falla.** En `221_consultas_pgadmin.sql`, escribe y ejecuta en pgAdmin un `INSERT` en `raw_dbt_diego.ventas_fuente_217` con esta línea:

| fila_id | fecha_texto | producto_id_texto | categoria_texto | cantidad_texto | precio_texto |
| --- | --- | --- | --- | --- | --- |
| F06 | 2026-09-03 | P02 | papeleria | 0 | 5.00 |

Vuelve a ejecutar las dos pruebas. Esperado: `prueba_cantidad_positiva_219` con **FAIL 1** y `prueba_importe_cuadra_219` con **PASS**. En el resumen: **`PASS=1`** y **`ERROR=1`**.

**Paso 3. Repara y confirma.** En el mismo archivo, agrega y ejecuta un `DELETE` que quite solo `F06`. Ejecuta las pruebas otra vez. Esperado: **`PASS=2`**.

## Preguntas de comprensión

1. ¿En qué se diferencia una prueba singular de una prueba como `unique`?
2. En el paso 2, ¿por qué la prueba del importe siguió pasando aunque la cantidad era 0?
3. ¿Por qué el `WHERE` de una prueba describe lo que está **mal** y no lo que está bien?

**Lo que repasas:** pruebas de datos (220), capas y `ref()` (215–217), grano de los hechos (219) y fichas de métrica (211).
