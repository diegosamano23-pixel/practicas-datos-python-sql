# Ejercicio 236. Tabla dinámica y reconciliación

Es el último ejercicio de hojas de cálculo antes de abrir Power BI. Junta lo de los tres anteriores: un resumen hecho en Excel se **compara contra SQL**, que es la fuente que ya probaste en tu Proyecto 6.

## La idea (una sola)

**Reconciliar** es comparar dos resúmenes de los mismos datos y explicar cada diferencia. Se hace de lo general a lo particular:

1. Primero, los **totales por grupo** (por ejemplo, por canal): filas e importe.
2. Después, solo en el grupo que no cuadra, **línea por línea**, hasta encontrar la causa.

Una **tabla dinámica** es la forma rápida de hacer el resumen por grupo en Excel. Es el `GROUP BY` de las hojas de cálculo.

| SQL | Tabla dinámica |
| --- | --- |
| `GROUP BY canal` | Campo `canal` en **Filas** |
| `SUM(importe_bruto)` | `importe_bruto` en **Valores**, como «Suma» |
| `COUNT(*)` | Cualquier campo de texto en **Valores**, como «Cuenta» |

**Por qué importa en equipos reales:** cuando un tablero y una hoja de Excel dan cifras distintas, la conversación «¿cuál está bien?» se resuelve con una reconciliación documentada, no con opiniones. Además, reconciliar contra la fuente es como se valida un tablero nuevo antes de publicarlo. Lo harás en el 252 con Power BI.

**Términos nuevos:**
- **Reconciliación (conciliación):** comparar dos resultados que deberían coincidir y explicar cada diferencia. En el 230 la hiciste dentro de dbt, contra los JSON; aquí se hace entre Excel y SQL.
- **Tabla dinámica:** un resumen que agrupa y agrega una tabla sin escribir fórmulas.
- **Fuente de verdad:** la fuente que se toma como referencia cuando dos resultados no coinciden, porque está probada y documentada.

## Cómo crear una tabla dinámica

No hay funciones nuevas. Se hace desde el menú (Excel en español):

1. Haz clic dentro de la tabla de datos.
2. **Insertar > Tabla dinámica**. Acepta el rango y elige **Nueva hoja de cálculo**.
3. En el panel de la derecha, arrastra los campos:
   - a **Filas**, el campo por el que agrupas;
   - a **Valores**, el campo que sumas o cuentas.
4. Si un campo numérico aparece como «Cuenta de…», haz clic en él > **Configuración de campo de valor** > **Suma**. Si un número de la fuente estuviera guardado como texto (233), la tabla dinámica lo contaría en lugar de sumarlo.
5. Si cambias los datos, la tabla dinámica **no se actualiza sola**: clic derecho > **Actualizar**.

## Ejemplo (otros datos)

Una biblioteca tiene sus multas en Excel y en una base de datos.

**Datos en Excel** (cinco filas):

| sucursal | multa |
| --- | --- |
| centro | 10 |
| centro | 20 |
| norte | 5 |
| norte | 15 |
| sur | 30 |

**Tabla dinámica** (Filas: `sucursal`; Valores: «Cuenta de sucursal» y «Suma de multa»):

| Etiquetas de fila | Cuenta de sucursal | Suma de multa |
| --- | --- | --- |
| centro | 2 | 30 |
| norte | 2 | 20 |
| sur | 1 | 30 |
| **Total general** | **5** | **80** |

**La misma pregunta en SQL**, ejecutable en pgAdmin:

```sql
SELECT sucursal, COUNT(*) AS filas, SUM(multa) AS total
FROM (VALUES ('centro', 10), ('centro', 20), ('norte', 5),
             ('norte', 15), ('norte', 40), ('sur', 30)) AS m(sucursal, multa)
GROUP BY sucursal
ORDER BY sucursal;
-- centro | 2 | 30
-- norte  | 3 | 60
-- sur    | 1 | 30
```

**Reconciliación:**

| sucursal | filas Excel | filas SQL | total Excel | total SQL | diferencia |
| --- | --- | --- | --- | --- | --- |
| centro | 2 | 2 | 30 | 30 | 0 |
| norte | 2 | 3 | 20 | 60 | −40 |
| sur | 1 | 1 | 30 | 30 | 0 |

Solo `norte` no cuadra: hay 1 fila menos y 40 menos. El siguiente paso es listar en SQL las filas de `norte` y compararlas con las de Excel. La que falta es la multa de 40.

Si quieres probarlo, arma la tabla dinámica en un libro nuevo con las cinco filas y ejecuta la consulta en pgAdmin. Este ejemplo no se entrega.

## Tu práctica (3 pasos)

Alguien del equipo exportó a Excel la tabla de hechos de tu Proyecto 6 para que la gerente haga sus propios resúmenes. La gerente dice que la venta de un canal «no le cuadra» con lo que tú le reportaste.

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Exportación (preparada por el docente, **no se modifica**) | `Unidad 10/` | `236_export_almacen.xlsx` |
| Tu copia con la tabla dinámica | `Unidad 10/` | `236_conciliacion.xlsx` |
| Consultas de pgAdmin, base `northwind` | `Unidad 10/` | `236_consultas.sql` |
| Tu reconciliación | `Unidad 10/` | `236_conciliacion.md` |

Recuerda que en pgAdmin se escribe `dbt_diego_dev.fct_ventas_p6`, no `{{ ref() }}`.

**Paso 1. Resumen en Excel.**
1. Abre `236_export_almacen.xlsx` y guárdalo de inmediato como `236_conciliacion.xlsx`. Trabaja solo en la copia.
2. Crea una tabla dinámica con `canal` en Filas y, en Valores, la **cuenta** de filas y la **suma** de `importe_bruto`.
3. Anota el resultado en `236_conciliacion.md`.

**Paso 2. El mismo resumen en SQL y la comparación.**
1. En `236_consultas.sql`, escribe la consulta que da filas e importe por canal desde `dbt_diego_dev.fct_ventas_p6`. Ejecútala en pgAdmin y anota el resultado como comentario.
2. En `236_conciliacion.md`, arma la tabla de reconciliación con estas columnas: canal, filas Excel, filas SQL, importe Excel, importe SQL y diferencia.

**Paso 3. Encuentra la causa.**
1. Solo para el canal que no cuadra, escribe en `236_consultas.sql` una consulta que liste sus líneas con `origen`, `pedido_id`, `producto_id` e `importe_bruto`. Compárala con las filas de ese canal en Excel.
2. En `236_conciliacion.md`, escribe en dos o tres frases:
   - qué línea falta o sobra, identificada con su clave completa `(origen, pedido_id, producto_id)`;
   - cuánto explica de la diferencia;
   - cuál de las dos fuentes tomas como fuente de verdad y por qué.

**Criterios de comprobación:**
- las diferencias de la reconciliación están explicadas por completo: después de tu explicación, no queda ningún peso sin aclarar;
- el total de SQL coincide con el de tu Proyecto 6 (2017.00);
- `236_export_almacen.xlsx` queda sin cambios.

Al terminar, **guarda y cierra Excel** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué se compara primero por canal y no línea por línea desde el inicio?
2. ¿Por qué conviene comparar también el número de filas y no solo el importe?
3. ¿Por qué tomaste esa fuente como fuente de verdad? ¿Qué tendría que cumplir la otra para que confiaras igual en ella?

**Lo que repasas:**
- `GROUP BY`, `COUNT(*)` y `SUM`, como en tu consulta del 232;
- conciliación contra la fuente (230);
- clave completa del pedido con su `origen` (229);
- tipos de dato (233): un número guardado como texto se cuenta en vez de sumarse.
