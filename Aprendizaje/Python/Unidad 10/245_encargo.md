# Ejercicio 245. Contexto de filtro

Tus medidas del 243 y el 244 se escriben una vez, pero dan un número distinto en cada celda. ¿Cómo sabe `Ventas` qué filas sumar en la fila «web»? Por el **contexto de filtro**. En este ejercicio aprendes a **predecir** qué va a mostrar una medida antes de hacer clic. Esa predicción la haces con SQL, que ya dominas.

## La idea (una sola)

Cada celda de una gráfica calcula la medida con **todos los filtros que le tocan**, juntos:

| De dónde viene el filtro | Ejemplo | Equivalente en SQL |
| --- | --- | --- |
| La fila de la tabla | la fila `web` | `WHERE canal = 'web'` |
| Una **segmentación** (*slicer*) | `categoria = Papelería` | `AND categoria = 'Papelería'` |
| Otra segmentación | `fecha = 2026-11-12` | `AND fecha = '2026-11-12'` |
| La fila **Total** | ninguna fila: solo las segmentaciones | sin el filtro de canal |

Ese conjunto de filtros es el **contexto de filtro**. La medida no cambia: cambian las filas que recibe. Por eso puedes predecir cualquier celda con un `SELECT ... WHERE ...`.

Dos consecuencias:
- si con los filtros no queda ninguna fila para un canal, ese canal **desaparece** de la tabla, porque su medida queda en blanco;
- el filtro de una dimensión llega a los hechos por la relación del 241. Una segmentación de `categoria` filtra `dim_producto_p6`, y la relación lleva ese filtro a `fct_ventas_p6`.

**Por qué importa en equipos reales:** cuando alguien pregunta «¿por qué este número cambió al hacer clic?», la respuesta es el contexto de filtro. Quien sabe predecirlo puede revisar un tablero sin adivinar.

**Términos nuevos:**
- **Contexto de filtro:** el conjunto de filtros activos para una celda: su fila, su columna, las segmentaciones y los filtros del informe.
- **Segmentación de datos (*slicer*):** un objeto visual con botones o casillas que filtra las demás gráficas de la página.

## Herramientas nuevas (Power BI en español)

| Dónde | Qué hace |
| --- | --- |
| Panel **Visualizaciones > Segmentación de datos** | Crea un filtro visible. Arrastra una columna a su campo |
| Segmentación de una fecha | Por defecto aparece como un control deslizante «Entre». Para elegir días sueltos: **Formato > Configuración de la segmentación > Estilo > Lista** |
| Ctrl + clic en otro valor | Selecciona varios valores de la misma segmentación |
| La goma de borrar de la segmentación | Quita su selección |

## Ejemplo (otros datos)

Usa el informe del ejemplo del 241, con `241_ej_prestamos.csv`, `241_ej_socios.csv` y `241_ej_libros.csv`, o vuelve a crearlo. No se entrega.

1. Ten la **Tabla** con `nombre` y el recuento de `prestamo_id`: Ana 2, Luis 2, Marta 1 y total 5.
2. Agrega una **Segmentación de datos** con `genero` (de libros).
3. **Antes de hacer clic, predice.** ¿Qué préstamos son de Novela? P2 (Ana, L2), P4 (Marta, L3) y P5 (Luis, L2). Predicción: Ana 1, Luis 1, Marta 1 y total 3.
4. Haz clic en **Novela**: coincide.
5. **Predice Cuento:** P1 (Ana) y P3 (Luis). Marta no tiene ningún préstamo de cuento, así que **desaparece**. Total 2. Haz clic y compruébalo.

El filtro empezó en `libros`, viajó por la relación hasta `prestamos`, y la tabla agrupó por `socios`.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu informe con segmentaciones | `Unidad 10/` | `245_contexto_p6.pbix` |
| Consultas de predicción, base `northwind` | `Unidad 10/` | `245_consultas.sql` |
| Tus predicciones y resultados | `Unidad 10/` | `245_contexto.md` |

Abre tu `244_conteos_p6.pbix` y guárdalo de inmediato como `245_contexto_p6.pbix`. Trabaja solo en la copia. Usa la tabla del 244, con `canal`, `Líneas`, `Pedidos` y `Ticket promedio`.

**En cada paso, primero la predicción y luego el clic.** Escribe la consulta y anota su resultado **antes** de tocar la segmentación.

**Paso 1. Segmentación por categoría.**
1. Agrega una **Segmentación de datos** con `categoria` (de `dim_producto_p6`). No selecciones nada todavía.
2. **Predicción:**
   - en `245_contexto.md`, escribe qué canales esperas ver si eliges **Papelería**, y por qué;
   - en `245_consultas.sql`, escribe la consulta que da, por canal, `Líneas`, `Pedidos` y `Ticket promedio` **solo para Papelería**. Usa `JOIN` con `dim_producto_p6` por `producto_sk` y `WHERE categoria = 'Papelería'`. Agrega también la consulta del total, sin `GROUP BY`. Anota los resultados.
3. Selecciona **Papelería** y compara. Anota si coincidió.

**Paso 2. Segmentación por fecha.**
1. Quita la selección de categoría. Agrega otra segmentación con `fecha` (de `dim_fecha_p6`), en estilo **Lista**.
2. **Predicción con SQL** para **2026-11-12**, por canal y total, con `WHERE fecha = '2026-11-12'`. Anótala.
3. Selecciona ese día y compara.

**Paso 3. Los dos filtros juntos.**
1. Con 2026-11-12 seleccionado, elige también **Papelería**.
2. **Predicción con SQL** con las dos condiciones del `WHERE`. Anótala.
3. Compara y guarda el informe.

**Criterios de comprobación:**
- cada predicción está anotada **antes** de su comprobación, con su consulta;
- las tres predicciones coinciden con Power BI, en cada canal y en el total;
- los canales que desaparecen están explicados.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. Con Papelería seleccionada, ¿por qué desaparece `sin_canal`?
2. Con Papelería seleccionada, el `Ticket promedio` de `web` cuenta 3 pedidos, pero el pedido `P101` de `api_pedidos` también compró una pluma, que no es Papelería. ¿Qué significa entonces ese «ticket promedio» filtrado? ¿Es el ticket completo de esos pedidos?
3. ¿Cómo llega el filtro de `categoria`, que está en `dim_producto_p6`, hasta `fct_ventas_p6`? ¿Qué pasaría si esa relación no existiera?

**Lo que repasas:**
- relaciones y dirección del filtro (241);
- medidas, conteo distinto y medidas no aditivas (243 y 244);
- `JOIN` y `WHERE` en SQL;
- definir exactamente qué mide una métrica (228 y 231).
