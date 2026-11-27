# Ejercicio 225. Cambios históricos

## La idea (una sola)

En el 224 viste el límite del modelo incremental: si se corrige una venta **anterior** a la última fecha cargada, el lote normal no la toma y la tabla se queda con el dato viejo. Reconstruir todo con `--full-refresh` funciona, pero con años de datos es lento.

La alternativa es **reprocesar solo el periodo afectado**: decirle a dbt «esta vez, toma el lote desde tal fecha». Y como las cifras de reportes ya publicados van a cambiar, hay que **documentar el impacto**: cuánto valía la métrica antes, cuánto vale después y por qué.

**Por qué se usa en equipos reales:** las correcciones atrasadas son normales (devoluciones, errores de captura). Si una cifra del mes pasado cambia sin explicación, nadie confía en el reporte. Con el reproceso documentado, cualquiera puede ver qué cambió, cuánto y por qué.

## Sintaxis nueva

**1. Variables de dbt: `var()` y `--vars`.** Una variable es un valor que pasas al ejecutar, sin editar el modelo:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select fct_prestamos --vars "{reproceso_desde: 2026-11-01}"
```

Dentro del modelo se lee con `var('reproceso_desde')`. Con un segundo valor, `var('reproceso_desde', none)`, si nadie pasó la variable devuelve `none` (vacío) en lugar de marcar error.

**2. Un `if` dentro de otro.** El filtro elige entre dos ventanas:

```sql
{% if is_incremental() %}
    {% if var('reproceso_desde', none) %}
WHERE fecha >= '{{ var('reproceso_desde') }}'
    {% else %}
WHERE fecha >= (SELECT MAX(fecha) FROM {{ this }})
    {% endif %}
{% endif %}
```

| Cómo ejecutas | Filtro que queda |
| --- | --- |
| Primera vez (la tabla no existe) | Ninguno: carga todo |
| `dbt run` normal | `fecha >= (SELECT MAX(fecha) FROM ...)`, como en el 224 |
| `dbt run --vars "{reproceso_desde: 2026-11-01}"` | `fecha >= '2026-11-01'` |

Con `delete+insert`, las filas del periodo se borran y se insertan otra vez, ya corregidas. Las demás no se tocan.

## Ejemplo ejecutable: documentar el impacto

Con otros datos. Ejecútalo en pgAdmin, en una pestaña nueva de cualquier base. Compara una métrica antes y después de un reproceso:

```sql
CREATE TEMP TABLE metrica_antes (fecha DATE PRIMARY KEY, minutos INTEGER NOT NULL);
INSERT INTO metrica_antes VALUES ('2026-11-01', 100), ('2026-11-02', 80);

CREATE TEMP TABLE metrica_despues (fecha DATE PRIMARY KEY, minutos INTEGER NOT NULL);
INSERT INTO metrica_despues VALUES ('2026-11-01', 130), ('2026-11-02', 80);

SELECT a.fecha,
       a.minutos AS antes,
       d.minutos AS despues,
       d.minutos - a.minutos AS diferencia,
       ROUND(100.0 * (d.minutos - a.minutos) / a.minutos, 1) AS cambio_pct
FROM metrica_antes AS a
INNER JOIN metrica_despues AS d ON a.fecha = d.fecha
ORDER BY a.fecha;
```

Resultado: `2026-11-01 | 100 | 130 | 30 | 30.0` y `2026-11-02 | 80 | 80 | 0 | 0.0`. Solo cambió el día corregido, y el informe lo dice con números. El crecimiento porcentual lo viste en el 128.

## Tu práctica (3 pasos)

**Archivos de este ejercicio:**

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Modelo incremental (ya existe; lo modificas) | `Unidad 9/ventas_analiticas/models/` | `fct_ventas_incremental_224.sql` |
| Consultas de pgAdmin | `Unidad 9/` | `225_consultas_pgadmin.sql` |
| Informe de impacto | `Unidad 9/` | `225_impacto.md` |

Las consultas de pgAdmin van en la base **`northwind`**. Para medir la métrica, usa esta consulta sobre tu tabla incremental, que da el **importe por fecha**:

```sql
SELECT fecha, SUM(importe) AS importe
FROM dbt_diego_dev.fct_ventas_incremental_224
GROUP BY fecha
ORDER BY fecha;
```

Hoy debe dar: 2026-09-01 → **35.00** y 2026-09-02 → **50.00** (total **85.00**). Anótalo como «antes» en `225_impacto.md`.

**Paso 1. Agrega la ventana de reproceso.** Cambia el filtro de `fct_ventas_incremental_224.sql` por el `if` doble de la sintaxis. Ejecuta el `dbt run` normal (sin `--vars`). El importe por fecha debe seguir igual: 35.00 y 50.00.

**Paso 2. Llega una corrección atrasada.** En `225_consultas_pgadmin.sql`, cambia con `UPDATE` la `cantidad_texto` de **F01** (2026-09-01) de `'2'` a `'5'`. Su importe pasa de 20.00 a 50.00. Ejecuta el `dbt run` **normal** y vuelve a medir. Esperado: **sigue en 35.00 y 50.00**. En el log, dbt reporta un lote de **2** filas. El cambio no entró.

**Paso 3. Reprocesa el periodo y documenta.** Ejecuta:

```powershell
..\.venv_dbt\Scripts\dbt.exe run --select fct_ventas_incremental_224 --vars "{reproceso_desde: 2026-09-01}"
```

Esperado: un lote de **4** filas, y el importe por fecha queda en **65.00** y **50.00** (total **115.00**). En `225_impacto.md`, escribe:

1. Una tabla con fecha, antes, después y diferencia, y la del total.
2. En una o dos líneas: qué venta se corrigió y por qué cambió la cifra.

Al final, deja la fuente como estaba: regresa F01 a `'2'` y vuelve a ejecutar el reproceso desde 2026-09-01. Esperado: 35.00 y 50.00.

## Preguntas de comprensión

1. En el paso 2, ¿por qué la carga normal dejó el 1 de septiembre en 35.00 aunque F01 ya había cambiado?
2. ¿Qué hizo `--vars` en el paso 3 y por qué el lote fue de 4 filas?
3. ¿Por qué hay que documentar el antes y el después cuando se reprocesa un periodo?

**Lo que repasas:** modelo incremental y ventana de reproceso (224), crecimiento porcentual (128), conciliación de cifras (206) y métricas (211).
