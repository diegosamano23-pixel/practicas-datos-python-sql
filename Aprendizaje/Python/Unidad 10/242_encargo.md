# Ejercicio 242. Tabla calendario

Desde el 237 hay una pregunta abierta: tu `.pbix` pesa **26 MB** con solo 4 tablas pequeñas, y el del 238 pesa 45 KB. La hipótesis es que Power BI crea tablas de fechas ocultas, y una de tus columnas llega hasta el año 9999. En este ejercicio la compruebas y dejas el modelo con **un solo calendario**: el tuyo.

## La idea (una sola)

Un modelo de BI debe tener **una tabla calendario** propia, que cumpla tres condiciones:

1. tiene **una fila por día**, sin huecos ni repetidos;
2. **cubre todas las fechas** de la tabla de hechos;
3. está **marcada como tabla de fechas**, para que Power BI la use en los cálculos por periodo (248).

Cuando no la tienes, Power BI activa por defecto **Fecha y hora automáticas**: crea una tabla de fechas oculta **por cada columna de fecha**, del primer al último año que encuentra en ella. Con `valido_hasta = 9999-12-31`, esa tabla oculta tiene millones de días.

| | Fecha y hora automáticas | Tabla calendario propia |
| --- | --- | --- |
| Cuántas | Una oculta por cada columna de fecha | Una, visible y relacionada |
| Quién la define | Power BI | Tú: rango y columnas del negocio |
| Columnas | Año, trimestre, mes y día | Las que el negocio necesite: fin de semana, temporada, semana de cierre… |

**Por qué importa en equipos reales:** «la semana», «el mes» o «el día hábil» significan cosas distintas en cada negocio. Si el calendario lo define el equipo, todos los informes cuentan los periodos igual. Además, el modelo pesa menos y se actualiza más rápido.

**Términos nuevos:**
- **Tabla calendario (tabla de fechas):** una dimensión con una fila por día y columnas para agrupar: año, mes, día de la semana, fin de semana. Tu `dim_fecha_p6` ya lo es.
- **Fecha y hora automáticas:** la opción de Power BI que crea tablas de fechas ocultas. En un modelo con calendario propio se desactiva.
- **Marcar como tabla de fechas:** indicarle a Power BI cuál es el calendario oficial. Power BI comprueba que la columna de fecha sea única y sin vacíos.
- **Calendario del negocio:** las reglas propias de la empresa para agrupar días, por ejemplo qué cuenta como fin de semana.

## Herramientas nuevas (Power BI en español)

| Dónde | Qué hace |
| --- | --- |
| **Archivo > Opciones y configuración > Opciones > ARCHIVO ACTUAL > Carga de datos > Fecha y hora automáticas** | Activa o desactiva las tablas ocultas **solo para este informe** |
| **Vista de tabla**: selecciona la tabla > **Herramientas de tabla > Marcar como tabla de fechas** | Elige la columna de fecha del calendario oficial |
| Power Query: **Agregar columna > Columna condicional** | Crea una columna con una regla «si… entonces… si no…», sin escribir código |

**Columna condicional.** Se llena en un cuadro:

```text
Nombre de columna nueva: tipo_dia
Si  dia_semana  es mayor o igual que  6  entonces  fin de semana
De lo contrario:  entre semana
```

En el código M queda como `if [dia_semana] >= 6 then "fin de semana" else "entre semana"`. Es el `CASE WHEN ... THEN ... ELSE ... END` de SQL. En tu `dim_fecha_p6`, `dia_semana` usa la numeración ISO: 1 es lunes y 7 es domingo.

## Ejemplo (otros datos)

Usa [`242_ej_prestamos_fechas.csv`](242_ej_prestamos_fechas.csv), en `Unidad 10/`, con 3 préstamos. El préstamo P3 no tiene fecha límite y alguien le puso `9999-12-31`. No se entrega.

```text
prestamo_id,fecha_prestamo,fecha_limite
P1,2026-12-01,2026-12-08
P2,2026-12-02,2026-12-09
P3,2026-12-05,9999-12-31
```

1. En un informe nuevo, carga el archivo con **Cargar**. Guárdalo como `prueba_fechas.pbix` en tu carpeta de Descargas, fuera del proyecto. Mira su tamaño en el Explorador de archivos: **varios MB** por 3 filas.
2. Ve a **Archivo > Opciones y configuración > Opciones > ARCHIVO ACTUAL > Carga de datos** y quita la marca de **Fecha y hora automáticas**. Aceptar.
3. Guarda otra vez y mira el tamaño: ahora son **decenas de KB**. La tabla oculta de `fecha_limite` iba de 2026 a 9999: casi 3 millones de días.
4. Borra `prueba_fechas.pbix`.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu modelo con calendario | `Unidad 10/` | `242_calendario_p6.pbix` |
| Tus notas | `Unidad 10/` | `242_calendario.md` |

**Paso 1. Comprueba la hipótesis.**
1. Abre tu `241_modelo_p6.pbix` y guárdalo de inmediato como `242_calendario_p6.pbix`. En el Explorador de archivos, anota su tamaño.
2. Desactiva **Fecha y hora automáticas** para este archivo, guarda y anota el tamaño nuevo.
3. En `242_calendario.md`, anota:
   - los dos tamaños;
   - qué columna de tu modelo causaba el problema y por qué.

**Paso 2. Marca el calendario.**
1. En la vista de tabla, selecciona `dim_fecha_p6` y márcala como tabla de fechas, con la columna `fecha`. Si Power BI muestra un error de validación, anótalo.
2. Comprueba las tres condiciones de la idea y anota cómo comprobaste cada una:
   - **una fila por día:** cuántas filas tiene y cuántos días tiene noviembre;
   - **sin huecos:** la primera y la última fecha;
   - **cubre los hechos:** la fecha mínima y la máxima de `fct_ventas_p6`. Puedes verlas en la vista de tabla, con el filtro de la columna, o en pgAdmin con `MIN(fecha)` y `MAX(fecha)`.

**Paso 3. Agrega una regla del negocio.**
1. En Power Query, en la consulta `dim_fecha_p6`, agrega la columna condicional `tipo_dia`: `fin de semana` si `dia_semana` es 6 o 7, y `entre semana` si no. **Cerrar y aplicar.**
2. Crea un objeto visual **Tabla** con `tipo_dia` y el **recuento** de `fecha`, ambos de `dim_fecha_p6`. Anota cuántos días de noviembre de 2026 son de cada tipo.
3. Crea otra **Tabla** con `tipo_dia` y la suma de `importe_bruto` de `fct_ventas_p6`. Anota el resultado y explica por qué sale así, revisando qué días de la semana fueron el 11 y el 12 de noviembre.
4. Guarda el informe.

**Criterios de comprobación:**
- el archivo pesa mucho menos después de desactivar Fecha y hora automáticas;
- `dim_fecha_p6` está marcada como tabla de fechas, sin errores;
- `tipo_dia` suma 30 días en total;
- la suma de `importe_bruto` por `tipo_dia` da 2,017.00 en total.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué tu modelo pesaba 26 MB, y qué tiene que ver la forma en que construiste la SCD 2 en el 229?
2. Si en diciembre llega una venta del 2026-12-03, ¿qué pasaría con ella en tus gráficas por fecha, con el calendario actual? ¿Qué tendrías que cambiar y dónde?
3. ¿Por qué conviene que «fin de semana» sea una columna del calendario y no un filtro que cada persona arma en su gráfica?

**Lo que repasas:**
- SCD 2 y `valido_hasta = 9999-12-31` (213 y 229);
- `dim_fecha_p6` con `generate_series` (229);
- relaciones `*:1` (241);
- Power Query y pasos aplicados (238);
- `CASE WHEN` en SQL.
