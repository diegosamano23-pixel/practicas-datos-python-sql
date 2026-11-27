# Ejercicio 218. Modelos de staging

## La idea (una sola)

Staging es la primera transformación de una tabla fuente. Su trabajo es dejar los campos en una forma consistente: nombres útiles, tipos correctos y textos limpios. **Debe conservar la granularidad y las filas de la fuente.** Los cálculos de negocio van en modelos posteriores; los resúmenes, en los marts.

En el ejercicio anterior, `stg_ventas_217` ya convirtió la fecha, cantidad y precio, y limpió espacios. Ahora vas a reforzar una regla de limpieza: las categorías deben quedar en minúsculas, sin espacios sobrantes.

## Sintaxis nueva

Para quitar espacios y estandarizar un texto, combina `BTRIM` y `LOWER`:

```sql
LOWER(BTRIM(categoria_texto)) AS categoria
```

1. `BTRIM` quita espacios al principio y al final.
2. `LOWER` convierte las letras a minúsculas.
3. `AS categoria` da al resultado un nombre claro para las capas posteriores.

Por ejemplo, `'  PAPELERIA  '` queda como `'papeleria'`. Esta regla de presentación es distinta de una regla de negocio: no decide qué categoría es válida ni calcula importes.

## Ejemplo ejecutable

Ejecuta esta consulta en pgAdmin para observar la transformación:

```sql
SELECT
    categoria_texto AS categoria_original,
    LOWER(BTRIM(categoria_texto)) AS categoria_limpia
FROM (
    VALUES
        ('  PAPELERIA  '),
        ('Oficina ')
) AS muestra(categoria_texto);
```

Resultado esperado:

| categoria_original | categoria_limpia |
| --- | --- |
| `  PAPELERIA  ` | `papeleria` |
| `Oficina ` | `oficina` |

`LOWER` no elimina tildes ni corrige palabras mal escritas. Solo cambia las mayúsculas a minúsculas; `BTRIM` elimina espacios de los extremos.

## Tu práctica (4 pasos)

Continúa en `ventas_analiticas`; no necesitas crear otra fuente ni instalar paquetes.

**Paso 1. Conserva la fuente.** No modifiques `raw_dbt_diego.ventas_fuente_217`. Staging debe transformar una salida nueva, no reescribir el registro de origen.

**Paso 2. Normaliza la categoría en staging.** En `models/stg_ventas_217.sql`, modifica la expresión de `categoria` para que quite los espacios y convierta a minúsculas. Conserva las demás columnas, conversiones y nombres que utilizan los modelos siguientes.

**Paso 3. Conserva la granularidad.** Revisa que `stg_ventas_217` siga devolviendo una fila por `fila_id`. No agregues `GROUP BY` ni calcules `importe` en staging; el importe pertenece a `int_ventas_217`.

**Paso 4. Reconstruye y compara.** Desde `ventas_analiticas`, ejecuta el mart y sus dependencias:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select "+mart_ventas_217"
```

Comprueba en pgAdmin:

```sql
SELECT *
FROM dbt_diego_dev.stg_ventas_217
ORDER BY fila_id;

SELECT *
FROM dbt_diego_dev.mart_ventas_217
ORDER BY fecha, categoria;
```

La fuente y staging deben tener **4 filas**. El mart debe conservar los mismos tres importes diarios: **35.00**, **40.00** y **10.00**, con un total de **85.00**.

## Preguntas de comprensión

1. ¿Por qué staging conserva el mismo número de filas que la fuente en esta práctica?
2. ¿Por qué `importe = cantidad * precio_unitario` se calcula en intermediate y no en staging?
3. ¿Qué diferencia hay entre convertir `PAPELERIA` a `papeleria` y corregir una categoría mal escrita?
4. Si el total del mart cambia después de limpiar mayúsculas, ¿qué compararías para encontrar la causa?

**Lo que repasas:** capas analíticas (215), `source()` y `ref()` (217), `BTRIM`, `LOWER`, alias, tipos y granularidad.
