# Ejercicio 243. Columna calculada frente a medida

Primer contacto con **DAX**, el lenguaje de fórmulas de Power BI. Hasta ahora, Power BI sumaba solo lo que arrastrabas. Desde aquí defines tus propios cálculos. Hay dos lugares donde escribirlos, y elegir mal da cifras incorrectas sin ningún error.

## La idea (una sola)

| | Columna calculada | Medida |
| --- | --- | --- |
| **Cuándo se calcula** | Una vez, al cargar o actualizar los datos | Cada vez que una gráfica la muestra |
| **Para qué filas** | Fila por fila: cada fila tiene su valor guardado | Para el grupo de filas de cada celda de la gráfica |
| **Dónde se ve** | Como una columna más en la vista de tabla | Solo dentro de las gráficas |
| **Sirve para** | Valores de **una fila**: el importe con IVA de esta línea, la clasificación de un día | Totales y **razones** de un grupo: ventas del canal, precio medio del canal |

La regla práctica: **si el resultado se puede sumar fila por fila, puede ser columna. Si es una razón, un promedio o un total de un grupo, es una medida.**

Ejemplo del error: el **precio medio por unidad** de un canal no es el promedio de los precios de sus líneas. Es `ventas del canal / unidades del canal`. Un promedio simple trata igual una línea de 1 unidad que una de 5. Es el mismo error del promedio de promedios del 231.

**Por qué importa en equipos reales:** las medidas son la «capa de métricas» del tablero. Una medida `Ventas` se define una vez y todas las gráficas la usan igual, como tus fichas de métrica del 228.

**Términos nuevos:**
- **DAX:** el lenguaje de fórmulas de Power BI. Se parece a las fórmulas de Excel, pero trabaja con tablas y columnas en lugar de celdas.
- **Columna calculada:** una columna nueva cuyo valor se calcula para cada fila y se guarda en el modelo.
- **Medida:** un cálculo que se evalúa en el momento, para el grupo de filas que corresponde a cada celda de una gráfica.

## Sintaxis DAX nueva

Las referencias se escriben `tabla[columna]`. Si el nombre de la tabla tiene espacios, va entre comillas simples: `'mi tabla'[columna]`. Por eso conviene que tus tablas tengan nombres sin espacios.

**Columna calculada:** se crea con **Herramientas de tabla > Nueva columna** y se escribe en la barra de fórmulas.

```text
importe_con_iva = fct_ventas_p6[importe_bruto] * 1.16
```

- A la izquierda del `=` va el nombre de la columna nueva.
- `fct_ventas_p6[importe_bruto]` es el valor **de esa misma fila**.
- El resultado es una columna nueva, con un valor por fila.

**Medida:** se crea con **Inicio > Nueva medida**.

```text
Ventas = SUM(fct_ventas_p6[importe_bruto])
Precio medio = [Ventas] / [Unidades]
```

- `SUM(tabla[columna])` suma la columna para **las filas que la gráfica le pasa**: las del canal web en la fila «web», todas en el total.
- `[Ventas]`, con corchetes y sin tabla, usa otra medida.
- Una medida **no** puede escribir `fct_ventas_p6[importe_bruto]` sola, sin `SUM` u otra función de agregación, porque no está parada en una fila: trabaja con un grupo.

La división entre cero se cuida con `DIVIDE` en el 247. Aquí ningún canal tiene 0 unidades.

## Ejemplo (otros datos)

Usa [`243_ej_ventas_libros.csv`](243_ej_ventas_libros.csv), en `Unidad 10/`. No se entrega.

```text
libro,ejemplares,precio
Ficciones,1,200
Rayuela,3,100
Aura,1,50
```

1. En un informe nuevo, carga el archivo con **Cargar**. En el panel **Datos**, a la derecha, haz doble clic en el nombre de la tabla y cámbialo a `libros`.
2. **Columna calculada:** abre la **vista de tabla**, selecciona `libros` y haz clic en **Herramientas de tabla > Nueva columna**. Escribe `total = libros[ejemplares] * libros[precio]` y presiona Enter. Aparece la columna con **200, 300 y 50**.
3. **Medidas:** haz clic en **Inicio > Nueva medida** y escribe, una por una:
   - `Ventas = SUM(libros[total])`;
   - `Unidades = SUM(libros[ejemplares])`;
   - `Precio medio = [Ventas] / [Unidades]`.

   Aparecen en el panel Datos con un ícono de calculadora.
4. En la vista de informe, crea dos **Tarjetas**:
   - `Precio medio`: muestra **110**, que es 550 / 5;
   - la columna `precio`, cambiada a **Promedio** con la flecha del campo: muestra **116.67**, que es (200 + 100 + 50) / 3.

   El promedio simple trata igual a Rayuela (3 ejemplares) que a Aura (1). El precio medio por unidad es 110.
5. Cambia esa tarjeta a **Suma** de `precio`: muestra 350, una cifra que no significa nada. Por eso los precios no se suman.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu modelo con DAX | `Unidad 10/` | `243_medidas_p6.pbix` |
| Consulta de comprobación, base `northwind` | `Unidad 10/` | `243_consultas.sql` |
| Tus notas | `Unidad 10/` | `243_medidas.md` |

Abre tu `242_calendario_p6.pbix` y guárdalo de inmediato como `243_medidas_p6.pbix`. Trabaja solo en la copia.

**Paso 0. Nombres sin espacios.** En el panel **Datos**, cambia los nombres de las 4 tablas, quitando `dbt_diego_dev ` del inicio: `fct_ventas_p6`, `dim_producto_p6`, `dim_canal_p6` y `dim_fecha_p6`. Tus gráficas se actualizan solas.

**Paso 1. Columna calculada.**
1. En `fct_ventas_p6`, crea la columna `importe_con_iva = fct_ventas_p6[importe_bruto] * 1.16`.
2. En la vista de tabla, comprueba que aparece un valor por fila.
3. Agrégala a tu tabla por canal como **Suma** y anota los tres canales y el total en `243_medidas.md`.

**Paso 2. Medidas.**
1. En `fct_ventas_p6`, crea las medidas `Ventas`, `Unidades` (con `cantidad`) y `Precio medio` (`[Ventas] / [Unidades]`).
2. Crea una **Tabla** con `canal` (de `dim_canal_p6`), `Ventas`, `Unidades`, `Precio medio` y la columna `precio_unitario` como **Promedio**.
3. Anota la tabla en `243_medidas.md`, incluida la fila del total.

**Paso 3. Comprueba con SQL y explica.**
1. En `243_consultas.sql`, escribe la consulta que da por canal `SUM(importe_bruto)`, `SUM(cantidad)`, su división redondeada a 2 decimales y `AVG(precio_unitario)`. Anota el resultado.
2. En `243_medidas.md`, compara con Power BI y explica en dos frases por qué en `web` el `Precio medio` y el promedio de `precio_unitario` no coinciden, y cuál de los dos responde «¿a cuánto vendimos cada unidad en web?».
3. Guarda el informe.

**Criterios de comprobación:**
- `importe_con_iva` suma 2,339.72 en total;
- `Ventas` = 2,017.00 y `Unidades` = 20 en total;
- `Precio medio` por canal coincide con la división de SQL; en el total da 100.85;
- el promedio de `precio_unitario` coincide con `AVG` de SQL.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué `importe_con_iva` puede ser columna calculada, pero `Precio medio` tiene que ser medida?
2. En la fila del **total**, ¿cómo calcula Power BI el `Precio medio`? ¿Suma los precios medios de los canales, los promedia o hace otra cosa?
3. ¿Qué tienen en común la medida `Ventas` y tus fichas de métrica del 228?

**Lo que repasas:**
- promedio ponderado frente a promedio de promedios (231);
- fichas de métrica y denominadores (228 y 232);
- tablas, relaciones y filtros (241);
- `SUM`, `AVG` y `GROUP BY` en SQL.
