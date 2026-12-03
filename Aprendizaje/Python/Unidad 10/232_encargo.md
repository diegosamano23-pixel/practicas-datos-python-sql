# Ejercicio 232. Pregunta de negocio y KPI

Primer ejercicio de la **Unidad 10: Business Intelligence y Power BI** (232–259). En esta unidad tu almacén del Proyecto 6 se convierte en información que una persona del negocio usa para decidir. Antes de abrir Power BI hay que saber **qué** mostrar, **a quién** y **para qué**.

No hay sintaxis nueva. Es un ejercicio corto de definición, más una consulta SQL que ya sabes hacer.

## La idea (una sola)

Una cifra sola no es un KPI. Un **KPI** (*Key Performance Indicator*, indicador clave de desempeño) tiene tres partes:

| Parte | Qué es | Ejemplo (biblioteca) |
| --- | --- | --- |
| **Indicador** | Una cifra con fórmula exacta y denominador | % de préstamos devueltos a tiempo = devueltos a tiempo / préstamos que vencían esa semana |
| **Meta** | El valor que se considera bueno | ≥ 90 % |
| **Decisión** | Qué se hace si no se cumple | Si baja de 90 %, se envía un recordatorio 2 días antes del vencimiento |

Además tiene un **usuario** (quién lo mira) y una **frecuencia** (cada cuándo). En el ejemplo, la coordinadora lo revisa cada lunes.

«Préstamos de la semana: 340» es una **métrica descriptiva**: informa, pero sin meta ni decisión nadie sabe si 340 es bueno o malo, ni qué hacer.

**Por qué se usa en equipos reales:** un tablero lleno de cifras sin meta ni decisión se abre una vez y se olvida. Definir el KPI antes de construir evita gráficas que nadie usa.

**Términos nuevos:**
- **KPI:** indicador con meta y decisión, ligado a un objetivo del negocio.
- **Meta:** el valor de referencia. Puede ser un mínimo, un máximo o un rango. Si no hay dato real para fijarla, se marca como **supuesto**.

## Ejemplo (otros datos)

Ficha de un KPI para un gimnasio. Es texto, no se ejecuta:

```markdown
### KPI: Tasa de renovación mensual
- **Pregunta de negocio:** ¿Los socios siguen después de su primer mes?
- **Usuario y frecuencia:** gerente del gimnasio, el día 1 de cada mes.
- **Indicador:** socios que renovaron / socios cuya membresía vencía en el mes.
- **Meta:** ≥ 70 % (supuesto: no hay histórico todavía).
- **Decisión:** si baja de 70 %, llamar a los socios que no renovaron y ofrecer una clase de prueba.
- **Fuente:** tabla de membresías; grano: una fila por socio y periodo.
```

## Tu práctica (3 pasos)

Usa los datos de tu Proyecto 6 (`fct_ventas_p6` y sus dimensiones). El usuario es la **gerente de ventas de la papelería**.

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Fichas de KPI | `Unidad 10/` | `232_kpi.md` |
| Consulta del valor actual (base `northwind`) | `Unidad 10/` | `232_consultas.sql` |

Recuerda que en pgAdmin se escribe `dbt_diego_dev.nombre_tabla`, no `{{ ref() }}`.

**Paso 1. Dos KPI.** En `232_kpi.md` escribe dos fichas con el formato del ejemplo: pregunta de negocio, usuario y frecuencia, indicador (fórmula con numerador y denominador), meta, decisión y fuente con su grano.
- Elige preguntas distintas a las tres fichas del 228, o una de ellas convertida en KPI con meta y decisión.
- Si inventas la meta, márcala como **supuesto**.

**Paso 2. Una métrica que no es KPI.** En el mismo archivo, escribe una cifra que podrías sacar de `fct_ventas_p6` pero que **no** es un KPI, y explica en una frase qué le falta.

**Paso 3. Valor actual.** Elige uno de tus dos KPI y escribe en `232_consultas.sql` la consulta que calcula su valor con los datos actuales. Anota el resultado y di en `232_kpi.md` si **cumple o no** la meta.
- Criterio de comprobación: la fórmula de la consulta debe ser exactamente la de tu ficha (mismo numerador, mismo denominador).

## Preguntas de comprensión (una o dos frases)

1. ¿Qué diferencia hay entre una métrica descriptiva y un KPI?
2. ¿Por qué un KPI necesita usuario y frecuencia, y no solo fórmula?
3. ¿Qué pasa si la fórmula del KPI no dice su denominador? Da un ejemplo con tus datos.

**Lo que repasas:** fichas de métrica y denominadores (211 y 228), grano (205), `SUM`, `COUNT(DISTINCT …)` y `GROUP BY`.
