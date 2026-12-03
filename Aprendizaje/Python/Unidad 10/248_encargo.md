# Ejercicio 248. Inteligencia temporal

La gerente pregunta: «¿cómo vamos este mes contra el mes pasado?». Con tu Proyecto 6 no se puede responder, porque solo tiene ventas de dos días. Para este ejercicio, el docente preparó un registro diario de la papelería de **octubre y noviembre de 2026**, cortado el **20 de noviembre**: el mes actual todavía no termina.

## La idea (una sola)

Comparar periodos tiene dos partes:

1. **Mover el filtro de fecha.** Para cada mes, la medida calcula las ventas **del mes anterior**. Esto se hace con `CALCULATE` y una función de tiempo que desplaza las fechas del contexto, y solo funciona con una tabla calendario marcada (242).
2. **Comparar lo comparable.** Si noviembre llega solo hasta el día 20, compararlo con octubre completo da una caída falsa. Lo justo es comparar **los mismos días**: del 1 al 20 de noviembre contra el 1 al 20 de octubre.

| Comparación | Noviembre | Octubre | Variación |
| --- | --- | --- | --- |
| Mes completo contra mes incompleto | 1–20 | 1–31 | Engaña: parece una caída grande |
| Mismos días | 1–20 | 1–20 | Justa |

**Por qué importa en equipos reales:** el reporte «vamos 35 % abajo» a media quincena provoca decisiones apresuradas. En los tableros se aclara siempre si un periodo está **incompleto** y se compara contra el mismo tramo del periodo anterior.

**Términos nuevos:**
- **Inteligencia temporal:** cálculos que comparan o acumulan periodos usando el calendario, como el mes anterior, el acumulado del mes o el mismo periodo del año pasado.
- **Periodo incompleto:** un periodo que todavía no termina, o cuyos datos aún no llegan completos.
- **Mismo tramo:** comparar los mismos días del periodo anterior, por ejemplo del 1 al 20 contra el 1 al 20.

## Sintaxis DAX nueva

```text
Ventas mes anterior = CALCULATE([Ventas], DATEADD(calendario[fecha], -1, MONTH))
```

- `DATEADD(columna_de_fecha, número, intervalo)` toma las fechas que hay en el contexto de la celda y las **desplaza**. `-1, MONTH` significa un mes hacia atrás.
- Dentro de `CALCULATE`, ese conjunto desplazado **reemplaza** al filtro de fechas, como viste en el 246.
- En la fila «noviembre», el contexto son las fechas de noviembre; `DATEADD` las cambia por las de octubre.
- Si en el contexto solo están los días del 1 al 20 de noviembre, `DATEADD` devuelve del 1 al 20 de octubre. Así se compara el mismo tramo.
- Para que funcione, `calendario` debe estar **marcado como tabla de fechas** y relacionado con la tabla de ventas.

**Ordenar los meses:** una columna de texto como `nombre_mes` se ordena alfabéticamente, y noviembre quedaría antes que octubre. Selecciona `nombre_mes` y elige **Herramientas de columnas > Ordenar por columna > mes**.

## Ejemplo (otros datos)

Una biblioteca registra sus préstamos por día. Los datos de febrero llegan solo hasta el día 8. Usa [`248_ej_prestamos_dia.csv`](248_ej_prestamos_dia.csv) y [`248_ej_calendario.csv`](248_ej_calendario.csv), en `Unidad 10/`. No se entrega.

```text
fecha,prestamos
2026-01-05,10
2026-01-20,20
2026-02-03,5
2026-02-08,15
```

1. Carga los dos archivos. Renombra las tablas a `prestamos` y `calendario`.
2. Revisa en Power Query que `fecha` sea de tipo **Fecha** en las dos tablas.
3. Crea la relación `prestamos[fecha]` → `calendario[fecha]`, `*:1`. Marca `calendario` como tabla de fechas, con `fecha`.
4. Ordena `nombre_mes` por `mes`. Crea las medidas:

   ```text
   Préstamos = SUM(prestamos[prestamos])
   Préstamos mes anterior = CALCULATE([Préstamos], DATEADD(calendario[fecha], -1, MONTH))
   ```

5. Crea una **Tabla** con `nombre_mes` y las dos medidas: enero 30 y *(en blanco)*; febrero 20 y 30. Febrero parece ir peor, con 20 contra 30.
6. Agrega una **Segmentación** con `dia` y deja el rango del **1 al 10**. Ahora febrero tiene 20 contra 10 de enero en los mismos días: va **mejor**.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Ventas diarias de octubre y del 1 al 20 de noviembre (preparadas por el docente, **no se modifican**) | `Unidad 10/` | `248_ventas_diarias.csv` |
| Calendario de octubre y noviembre completos (preparado por el docente) | `Unidad 10/` | `248_calendario.csv` |
| Tu informe | `Unidad 10/` | `248_tiempo.pbix` |
| Tus notas | `Unidad 10/` | `248_tiempo.md` |

Este es un **informe nuevo**: no parte del Proyecto 6.

**Paso 1. Modelo con calendario.**
1. Carga los dos CSV y renombra las tablas a `ventas` y `calendario`. Revisa que `fecha` sea de tipo Fecha.
2. Relación `ventas[fecha]` → `calendario[fecha]`, `*:1` y con dirección Única. Marca `calendario` como tabla de fechas. Desactiva **Fecha y hora automáticas** (242).
3. Ordena `nombre_mes` por `mes`.
4. En `248_tiempo.md`, anota:
   - la primera y la última fecha de `ventas`, y de `calendario`;
   - qué periodo está incompleto.

**Paso 2. El mes anterior.**
1. Crea `Ventas = SUM(ventas[importe])` y `Ventas mes anterior` con `DATEADD`.
2. Crea una **Tabla** con `nombre_mes`, `Ventas` y `Ventas mes anterior`. Anótala.
3. Crea `Variación % = DIVIDE([Ventas] - [Ventas mes anterior], [Ventas mes anterior])`, con formato de porcentaje, y agrégala a la tabla. Anota cuánto «cayó» noviembre. Es la comparación engañosa. En el 249 verás a fondo la variación absoluta y la relativa.

**Paso 3. El mismo tramo.**
1. Agrega una **Segmentación** con `dia` y deja el rango del 1 al 20.
2. **Predice** antes de mover la segmentación: ¿qué mostrará `Ventas mes anterior` en la fila de noviembre? ¿Por qué cambia?
3. Anota la tabla con la segmentación y la variación del mismo tramo. Agrega `canal` como segunda columna de filas, o crea otra tabla por canal, y anota el resultado.
4. En dos frases, escribe lo que le dirías a la gerente sobre noviembre. Separa lo que muestran los datos de lo que no se puede saber todavía.
5. Guarda el informe.

**Criterios de comprobación:**
- sin segmentación: octubre 8,040 y noviembre 5,250; `Ventas mes anterior` en noviembre = 8,040, y la variación es −34.70 %;
- con días 1–20: octubre 5,360 y noviembre 5,250; `Ventas mes anterior` en noviembre = 5,360, y la variación es −2.05 %;
- por canal, del 1 al 20: tienda 3,135 contra 3,125, y web 2,115 contra 2,235;
- octubre muestra en blanco en `Ventas mes anterior`, porque no hay septiembre;
- tu mensaje a la gerente no presenta el −34.70 % como una caída real.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué `Ventas mes anterior` en octubre está en blanco?
2. ¿Por qué la segmentación de días cambia también el valor de `Ventas mes anterior`, y no solo el de `Ventas`?
3. En el corte del 20 de noviembre, ¿qué afirmación puedes hacer con seguridad sobre noviembre, y cuál todavía no?

**Lo que repasas:**
- tabla calendario marcada y Fecha y hora automáticas (242);
- relaciones `*:1` (241);
- `CALCULATE` reemplazando un filtro (246);
- no hacer afirmaciones que los datos no sostienen (242).
