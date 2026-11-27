# Ejercicio 231. Proyecto 6: defensa

Último ejercicio de la Unidad 9. Es una **defensa**: un caso nuevo, con datos que no conoces, donde aplicas sin guía paso a paso lo que construiste en el Proyecto 6.

Es un solo ejercicio en dos partes cortas, que se entregan una por una:

| Parte | Qué se defiende | Lo que ya sabes y reutilizas |
| --- | --- | --- |
| **A** | **Un reporte con fanout** | Fanout (210), SCD 2 y `producto_sk` (213 y 229) |
| B | Una métrica ambigua | Fichas de métrica (228) y clave del pedido con su origen (229) |

Las dos partes ya están en este archivo.

**No hay sintaxis nueva.** En una defensa lo que cuenta es encontrar el problema, demostrarlo con cifras, corregirlo y explicarlo.

**Por qué se hace en equipos reales:** al revisar un tablero o la consulta de un compañero, no basta con decir «está mal». Hay que mostrar la evidencia (antes y después), la causa y cómo evitar que se repita.

---

# Parte A. Un reporte con fanout

## El caso

Una cafetería con dos sucursales (`centro` y `norte`) tiene un almacén como el tuyo:

| Tabla | Grano | Notas |
| --- | --- | --- |
| `d231_dim_menu` | Una fila por **versión** de producto (SCD 2) | El café americano (`CAF`) subió de 30.00 a 34.00 el 2026-12-03 |
| `d231_fct_ventas` | Una fila por producto dentro de un ticket de una sucursal | Ya trae `producto_sk` e `importe` correctos |

Un compañero publicó el reporte «Ingreso por día y categoría» con esta consulta:

```sql
SELECT f.fecha, d.categoria, SUM(f.importe) AS ingreso
FROM dbt_diego_dev.d231_fct_ventas AS f
JOIN dbt_diego_dev.d231_dim_menu AS d
    ON f.producto_id = d.producto_id
GROUP BY f.fecha, d.categoria
ORDER BY f.fecha, d.categoria;
```

El reporte dice que **Bebidas vendió 272.00 el 2026-12-03**. A la gerente le parece demasiado.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Datos del caso (preparados por el docente) | `Unidad 9/proyecto_6/` | `231_datos.sql` |
| Tus consultas, con resultados anotados (base `northwind`) | `Unidad 9/proyecto_6/` | `231_consultas.sql`, sección `-- PARTE A` |
| Tu defensa por escrito | `Unidad 9/proyecto_6/` | `231_defensa.md`, sección `## Parte A` |

Todo se hace en **pgAdmin**, sin dbt, así que aquí escribes los nombres completos (`dbt_diego_dev.d231_...`).

**Paso 1. Carga el caso.** Abre `231_datos.sql` en pgAdmin (base `northwind`) y ejecútalo completo. La última consulta debe dar `4 | 8`.

**Paso 2. Demuestra el problema y corrígelo** en `231_consultas.sql`:
1. Ejecuta la consulta del compañero y anota su resultado.
2. Demuestra con cifras que el reporte no cuadra:
   - compara **cuántas filas** y **cuánto importe** hay en la tabla de hechos sola, contra lo que queda **después del join** del compañero, antes de agrupar;
   - identifica **qué producto** provoca la diferencia.
3. Escribe la consulta corregida y anota su resultado.

**Criterios de comprobación:**
- la suma de `ingreso` de tu consulta corregida debe ser igual a la suma de `importe` de la tabla de hechos sola;
- el join, antes de agrupar, debe conservar las mismas filas que la tabla de hechos.

**Paso 3. Escribe tu defensa** en `231_defensa.md`, con tus palabras y una o dos frases por punto:
1. **Síntoma:** qué cifra estaba mal y cuánto debía ser.
2. **Evidencia:** los conteos e importes de antes y después del join.
3. **Causa:** por qué pasa, con el producto concreto.
4. **Corrección:** qué cambiaste y por qué así sí cuadra.
5. **Prevención:** cuál de las pruebas de tu Proyecto 6 (230) habría detectado este tipo de error en un modelo, y cómo.

## Pregunta de comprensión

Si el compañero hubiera usado `LEFT JOIN` en lugar de `JOIN`, sin cambiar la condición `ON`, ¿se habría corregido el reporte? ¿Por qué?

---

# Parte B. Una métrica ambigua

## El caso

La gerente pidió el «ticket promedio» por sucursal y en total. El mismo compañero entregó estas dos consultas, sobre las mismas tablas de la parte A:

```sql
-- Reporte 1: por sucursal
SELECT
    sucursal,
    COUNT(DISTINCT ticket_id) AS tickets,
    ROUND(AVG(importe), 2)    AS ticket_promedio
FROM dbt_diego_dev.d231_fct_ventas
GROUP BY sucursal
ORDER BY sucursal;

-- Reporte 2: total de la cafetería
SELECT
    COUNT(DISTINCT ticket_id)                             AS tickets,
    ROUND(SUM(importe) / COUNT(DISTINCT ticket_id), 2)    AS ticket_promedio
FROM dbt_diego_dev.d231_fct_ventas;
```

Aquí no hay fanout: las consultas no tienen join. El problema es que **«ticket promedio» y «ticket» no están definidos**, y cada consulta los interpreta de una forma que no corresponde a lo que pidió la gerente.

Recuerda el grano de `d231_fct_ventas`: una fila por producto dentro de un ticket de una sucursal.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tus consultas, con resultados anotados (base `northwind`) | `Unidad 9/proyecto_6/` | `231_consultas.sql`, sección `-- PARTE B` |
| Ficha de métrica y defensa | `Unidad 9/proyecto_6/` | `231_defensa.md`, sección `## Parte B` |

**Paso 1. Ejecuta los dos reportes** y anota sus resultados. Después, sin corregir nada todavía, identifica **dos** ambigüedades:
- qué está promediando realmente el reporte 1;
- qué cuenta como «un ticket» en el reporte 2. Pista: revisa qué valores de `ticket_id` aparecen en cada sucursal.

**Paso 2. Escribe la ficha de métrica** «Ticket promedio» en `231_defensa.md`, con el formato de tus fichas del 228: pregunta, fórmula, incluye, no incluye, grano y denominador. Después escribe las dos consultas corregidas **siguiendo tu ficha** y anota sus resultados.

**Criterios de comprobación:**
- en cada sucursal, `tickets × ticket_promedio` debe dar, redondeado, el ingreso de esa sucursal;
- los tickets del total deben ser la suma de los tickets de las sucursales;
- el ingreso total sigue siendo 475.00.

**Paso 3. Escribe la defensa de la parte B** en `231_defensa.md`, con los mismos cinco puntos de la parte A: síntoma, evidencia, causa, corrección y prevención. En la prevención, explica qué parte de tu Proyecto 6 evitó este problema con los pedidos (228 y 229).

## Pregunta de comprensión

Con tus cifras corregidas, ¿el ticket promedio total es igual al promedio de los tickets promedio de las dos sucursales? ¿Por qué sí o por qué no?
