# Ejercicio 213 · Parte A. Dimensión con historia (SCD tipo 2)

El ejercicio 213 del plan tiene dos ideas: **guardar versiones** en la dimensión y **unir cada hecho con la versión correcta**. Se divide en dos partes, que cuentan como **un solo ejercicio**. Esta es la parte A.

## La idea (una sola)

En el tipo 1, cuando Ana se mudó, se sobrescribió su ciudad y se perdió Puebla. En el **tipo 2** no se sobrescribe nada: se **cierra** la fila anterior y se **agrega** una fila nueva. Cada fila es una **versión** del cliente, con las fechas en que fue válida.

| cliente_key | codigo | ciudad | valido_desde | valido_hasta | es_actual |
| ---: | --- | --- | --- | --- | --- |
| 1 | C01 | Puebla | 2026-01-01 | 2026-09-01 | false |
| 3 | C01 | Atlixco | 2026-09-01 | 9999-12-31 | true |

- **`valido_hasta` no se incluye:** la versión de Puebla vale hasta el 31 de agosto, y el 1 de septiembre ya es Atlixco. Así, cada día pertenece a **una sola** versión y no hay **solapamientos**.
- **`9999-12-31`** es una fecha muy lejana que significa «sigue vigente».
- **Por qué se usa en equipos reales:** permite responder «¿dónde vivía el cliente cuando compró?». Se usa cuando esa historia importa, como en la región de ventas de un vendedor o la categoría de un producto.

## Sintaxis nueva

**1. Cerrar la versión vigente** con `UPDATE` (ejercicio 47), filtrando la que está activa:

```sql
UPDATE dimension
SET valido_hasta = DATE '2026-09-01',
    es_actual = false
WHERE codigo = 'C01' AND es_actual;
```

**2. Buscar la versión válida en una fecha.** Una fecha cae en una versión si es mayor o igual que el inicio y **menor** que el fin:

```sql
WHERE DATE '2026-05-20' >= valido_desde
  AND DATE '2026-05-20' < valido_hasta
```

## Ejemplo ejecutable

Una biblioteca guarda la sede de cada socio con su historia. Ejecútalo en una pestaña nueva.

```sql
CREATE TEMP TABLE dim_socio_v_demo (
    socio_key INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo TEXT NOT NULL,             -- ya no es UNIQUE: se repite en cada versión
    nombre TEXT NOT NULL,
    sede TEXT NOT NULL,
    valido_desde DATE NOT NULL,
    valido_hasta DATE NOT NULL,
    es_actual BOOLEAN NOT NULL
);

INSERT INTO dim_socio_v_demo (codigo, nombre, sede, valido_desde, valido_hasta, es_actual)
VALUES ('S01', 'Rosa', 'Centro', DATE '2026-01-01', DATE '9999-12-31', true),
       ('S02', 'Iván', 'Sur', DATE '2026-01-01', DATE '9999-12-31', true);

-- Rosa se cambia a la sede Norte el 15 de junio: cerrar y agregar
UPDATE dim_socio_v_demo
SET valido_hasta = DATE '2026-06-15',
    es_actual = false
WHERE codigo = 'S01' AND es_actual;

INSERT INTO dim_socio_v_demo (codigo, nombre, sede, valido_desde, valido_hasta, es_actual)
VALUES ('S01', 'Rosa', 'Norte', DATE '2026-06-15', DATE '9999-12-31', true);

SELECT * FROM dim_socio_v_demo ORDER BY codigo, valido_desde;

-- ¿En qué sede estaba Rosa el 10 de marzo?
SELECT sede
FROM dim_socio_v_demo
WHERE codigo = 'S01'
  AND DATE '2026-03-10' >= valido_desde
  AND DATE '2026-03-10' < valido_hasta;
```

Resultados:

- La dimensión tiene 3 filas. Rosa aparece dos veces: Centro (clave 1, hasta el 2026-06-15, `false`) y Norte (clave 3, desde el 2026-06-15, `true`).
- El 10 de marzo, Rosa estaba en **Centro**. Ese día cae dentro de una sola versión.

## Tu práctica (3 pasos)

Guarda el script como `213a_scd_tipo2.sql` en la carpeta `Unidad 9`.

**Paso 1. Dimensión con vigencias.** Crea `dim_cliente_213` con `cliente_key` (`IDENTITY`), `codigo` (**sin** `UNIQUE`), `nombre`, `ciudad`, `valido_desde`, `valido_hasta` y `es_actual`. Carga C01 Ana Puebla y C02 Luis Cholula, válidos desde el **2026-01-01** y abiertos hasta el `9999-12-31`.

**Paso 2. Ana se muda.** Escribe en un comentario la política: `ciudad` es tipo 2. Ana se muda a **Atlixco** el **2026-09-01**. Cierra su versión vigente y agrega la nueva. Consulta la dimensión, ordenada por `codigo` y `valido_desde`. Esperado: **3 filas**. Ana tiene la clave 1 (Puebla, hasta el 2026-09-01, `false`) y la clave 3 (Atlixco, desde el 2026-09-01, `true`).

**Paso 3. Comprobaciones.**

1. **Una sola versión vigente por cliente.** Agrupa las filas con `es_actual` por `codigo` y muestra solo los que tengan más de una (`HAVING`, 205). Esperado: **ninguna fila**.
2. **Ciudad en una fecha.** Busca la ciudad de Ana el **2026-05-20** y el **2026-09-01**. Esperado: Puebla y **Atlixco**.

## Preguntas de comprensión

1. ¿Por qué `codigo` ya no puede ser `UNIQUE`? ¿Qué representa ahora cada fila de `dim_cliente_213`?
2. El 2026-09-01 aparece en las dos versiones de Ana: como `valido_hasta` de una y como `valido_desde` de otra. ¿Por qué la búsqueda de ese día devuelve solo Atlixco?
3. ¿Qué pasaría si hicieras el `INSERT` de la versión nueva pero olvidaras el `UPDATE`? ¿Qué comprobación del paso 3 lo detectaría?

**Lo que repasas:** `UPDATE` con `WHERE` (47), granularidad y `HAVING` (205), claves sustitutas (208), dimensión de fecha (209) y el tipo 1 (212).

---

## Ejercicio 213 · Parte B. Unir los hechos con la versión correcta

En la parte A construiste una dimensión que guarda el historial. Ahora usarás la fecha de cada venta para encontrar qué versión del cliente era válida cuando ocurrió.

### La idea (una sola)

El código `C01` aparece en dos filas de la dimensión: Ana en Puebla y Ana en Atlixco. Por eso, **unir solo por `codigo` duplica cada venta de Ana**. La unión también debe comprobar que la fecha de la venta esté dentro de la vigencia de esa versión:

```sql
venta.fecha_venta >= cliente.valido_desde
AND venta.fecha_venta < cliente.valido_hasta
```

El límite final sigue siendo exclusivo. Así, el 31 de agosto pertenece a Puebla y el 1 de septiembre pertenece a Atlixco.

### Sintaxis nueva

Para comprobar cuántas versiones encontró cada venta, usa `LEFT JOIN` y cuenta una columna que no sea nula en la dimensión, como `cliente_key`:

```sql
COUNT(cliente.cliente_key)
```

Después, `HAVING COUNT(cliente.cliente_key) <> 1` deja visibles las ventas que encontraron cero versiones o más de una. El resultado correcto de esta comprobación es que no aparezca ninguna fila.

### Tu práctica

Guarda el script como `213b_unir_ventas_version.sql` en la carpeta `Unidad 9`. Usa la dimensión `dim_cliente_213` que creaste en la parte A. Si abres una pestaña nueva en pgAdmin, recuerda que las tablas `TEMP` solo existen en la sesión donde se crearon; puedes volver a ejecutar el script de la parte A antes de continuar.

**Paso 1. Ventas de origen.** Crea `ventas_213b` con `venta_id` como clave primaria, `codigo`, `fecha_venta` e `importe`. Inserta estas cuatro ventas:

| venta_id | codigo | fecha_venta | importe |
| ---: | --- | --- | ---: |
| 901 | C01 | 2026-05-20 | 300.00 |
| 902 | C02 | 2026-05-20 | 200.00 |
| 903 | C01 | 2026-08-31 | 100.00 |
| 904 | C01 | 2026-09-01 | 150.00 |

**Paso 2. Resolver la versión de cada venta.** Une `ventas_213b` con `dim_cliente_213` usando el código **y** el intervalo de vigencia. Muestra `venta_id`, `fecha_venta`, `cliente_key`, `ciudad` e `importe`. Ordena por `venta_id`.

Comprueba que 901 y 903 corresponden a Puebla, 902 a Cholula y 904 a Atlixco. En particular, observa qué versión recibe cada una de las ventas de los dos días límite: 31 de agosto y 1 de septiembre.

**Paso 3. Comprobar que no hay duplicados ni ventas sin versión.** Usa `LEFT JOIN`, agrupa por venta y conserva con `HAVING` solo aquellas cuyo conteo de versiones encontradas no sea 1. La consulta debe devolver **cero filas**.

**Paso 4. Reporte por ciudad.** Con la unión temporal correcta, agrupa por ciudad y suma el importe. Debes obtener Puebla **400.00**, Cholula **200.00** y Atlixco **150.00**; el total debe ser **750.00**.

### Preguntas de comprensión

1. ¿Por qué unir solo con `codigo` produciría más filas de las cuatro ventas de origen?
2. ¿Qué problema detecta la comprobación del paso 3 si una venta no encuentra versión o encuentra dos?
3. ¿Por qué se usa `fecha_venta` para encontrar la versión y no solamente `es_actual`?

**Lo que repasas:** rangos de vigencia (213 A), `JOIN` (183–186), fanout (210), `GROUP BY` y `HAVING` (205), claves sustitutas (208).
