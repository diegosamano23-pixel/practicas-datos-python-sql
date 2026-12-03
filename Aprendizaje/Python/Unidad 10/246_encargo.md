# Ejercicio 246. CALCULATE

En el 245 viste que cada celda recibe un contexto de filtro: su fila y sus segmentaciones. A veces una medida necesita **otro** contexto. Por ejemplo, la participación de un canal en el total necesita, en la misma fila, las ventas del canal **y** las ventas de todos los canales. `CALCULATE` es la función que **cambia el contexto de filtro** de una medida.

## La idea (una sola)

```text
CALCULATE( medida , cambio de filtro )
```

`CALCULATE` toma el contexto de la celda, le aplica **solo** el cambio que escribiste y calcula la medida con ese contexto nuevo. Todos los demás filtros se quedan como estaban.

| Cambio que escribes | Qué hace con el filtro de esa columna | Ejemplo en la fila `tienda` |
| --- | --- | --- |
| `dim_canal_p6[canal] = "web"` | Lo **reemplaza**: la columna queda fija en web | Muestra las ventas de web, no las de tienda |
| `REMOVEFILTERS(dim_canal_p6)` | Lo **quita**: ningún filtro de canal | Muestra las ventas de todos los canales |

Lo que **no** nombras sigue filtrando. Si una segmentación tiene Papelería, `REMOVEFILTERS(dim_canal_p6)` quita el filtro de canal, pero Papelería sigue aplicándose.

**Por qué importa en equipos reales:** participaciones, comparaciones contra un canal de referencia y totales fijos se construyen con `CALCULATE`. Es la función más usada de DAX y la que más confunde. Por eso, en un equipo, cada medida con `CALCULATE` se explica en una frase: qué filtro cambia y cuál deja.

**Términos nuevos:**
- **`CALCULATE`:** función DAX que evalúa una medida con un contexto de filtro modificado.
- **`REMOVEFILTERS`:** función que, dentro de `CALCULATE`, quita los filtros de una tabla o de una columna.
- **Participación:** la parte de un total que corresponde a un grupo: ventas del grupo / ventas de todos. Ya la calculaste con `$H$12` en el 234.

## Sintaxis DAX nueva

```text
Ventas web = CALCULATE([Ventas], dim_canal_p6[canal] = "web")
Ventas todos los canales = CALCULATE([Ventas], REMOVEFILTERS(dim_canal_p6))
% del total = [Ventas] / [Ventas todos los canales]
```

- El primer argumento es la medida que se calcula.
- El segundo es el cambio de filtro. Un texto va entre comillas dobles (`"web"`).
- `REMOVEFILTERS(tabla)` quita los filtros de **toda** esa tabla. `REMOVEFILTERS(tabla[columna])` quita solo los de esa columna.
- A `% del total` se le da formato de porcentaje: selecciona la medida y elige **Herramientas de medidas > Formato > Porcentaje**.

## Ejemplo (otros datos)

Usa el informe del ejemplo del 241 (préstamos, socios y libros). No se entrega.

1. Crea la medida `Préstamos = COUNTROWS(241_ej_prestamos)`. Si renombraste la tabla, usa su nombre; si el nombre empieza con número, va entre comillas simples: `'241_ej_prestamos'`.
2. Crea tres medidas con `CALCULATE`:

   ```text
   Préstamos de Ana = CALCULATE([Préstamos], '241_ej_socios'[nombre] = "Ana")
   Préstamos de novela = CALCULATE([Préstamos], '241_ej_libros'[genero] = "Novela")
   Préstamos de todos = CALCULATE([Préstamos], REMOVEFILTERS('241_ej_socios'))
   ```

3. Crea una **Tabla** con `nombre` y las cuatro medidas:

   | nombre | Préstamos | Préstamos de Ana | Préstamos de novela | Préstamos de todos |
   | --- | --- | --- | --- | --- |
   | Ana | 2 | 2 | 1 | 5 |
   | Luis | 2 | 2 | 1 | 5 |
   | Marta | 1 | 2 | 1 | 5 |
   | **Total** | **5** | **2** | **3** | **5** |

4. Léelo en lenguaje simple:
   - **Préstamos de Ana** reemplaza el filtro de `nombre`: en la fila de Luis también muestra los de Ana.
   - **Préstamos de novela** filtra **otra** columna (`genero`), así que se **suma** al filtro de la fila: los préstamos de novela **de esa persona**.
   - **Préstamos de todos** quita el filtro de socios: el total en todas las filas.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu informe | `Unidad 10/` | `246_calculate_p6.pbix` |
| Tus predicciones y resultados | `Unidad 10/` | `246_calculate.md` |

Abre tu `245_contexto_p6.pbix` y guárdalo de inmediato como `246_calculate_p6.pbix`. Trabaja solo en la copia. Quita la selección de las dos segmentaciones.

**Paso 1. Reemplazar un filtro.**
1. Crea la medida `Ventas web` (con `CALCULATE` y `canal = "web"`).
2. **Predice** en `246_calculate.md` qué mostrará en cada fila de una tabla por canal y en el total, y por qué. Después agrega una **Tabla** con `canal`, `Ventas` y `Ventas web`, y compara.

**Paso 2. Quitar un filtro y calcular la participación.**
1. Crea `Ventas todos los canales` (con `REMOVEFILTERS`) y `% del total`. Dale formato de porcentaje.
2. **Predice** los tres porcentajes y el del total, y después agrégalos a la tabla. Comprueba que los porcentajes de los canales suman 100 %.

**Paso 3. Con una segmentación.**
1. Selecciona **Papelería** en la segmentación de categoría.
2. **Predice** antes de hacer clic:
   - ¿`Ventas todos los canales` sigue siendo 2,017.00 o cambia? ¿Por qué?
   - ¿qué porcentajes tendrán `tienda` y `web`?

   Usa tus resultados del 245 para la predicción.
3. Haz clic, compara y anota. Quita la selección y guarda el informe.

En cada paso, explica en una frase, en lenguaje simple, qué filtro cambia la medida y cuál deja.

**Criterios de comprobación:**
- `Ventas web` muestra 377.00 en todas las filas y en el total;
- sin segmentación: `Ventas todos los canales` = 2,017.00 en todas las filas, y `% del total` da 49.58 %, 31.73 % y 18.69 %, que suman 100 %;
- con Papelería: `Ventas todos los canales` = 225.00, y los porcentajes son `tienda` 17.78 % y `web` 82.22 %;
- cada predicción está anotada antes de su comprobación.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué `Ventas web` muestra 377.00 también en la fila de `tienda`?
2. Con Papelería seleccionada, ¿por qué `Ventas todos los canales` deja de ser 2,017.00?
3. Escribe en lenguaje simple, como se lo dirías a la gerente, qué significa «web: 82.22 %» cuando está seleccionada Papelería.

**Lo que repasas:**
- contexto de filtro y segmentaciones (245);
- medidas que usan otras medidas (243);
- participación con un total fijo, como `$H$12` (234);
- relaciones del modelo (241).
