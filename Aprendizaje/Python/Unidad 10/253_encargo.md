# Ejercicio 253. Rendimiento básico

Hasta ahora tus informes tenían unas cuantas decenas de filas, y todo respondía al instante. En un tablero real, la tabla de ventas puede tener cientos de miles o millones de filas. Ahí, dos medidas que dan **el mismo resultado** pueden tardar tiempos muy distintos. En este ejercicio **mides** cuánto tarda cada una, en lugar de adivinarlo, y documentas la mejora con números.

## La idea (una sola)

Para mejorar el rendimiento de un tablero se sigue un ciclo, igual que con el índice que mediste con `EXPLAIN ANALYZE` en la Unidad 9:

| Paso | Qué haces |
| --- | --- |
| 1. **Medir** | Registras cuánto tarda cada visual, con una herramienta y no a ojo |
| 2. **Encontrar el más costoso** | Comparas los tiempos y eliges el visual o la medida que más tarda |
| 3. **Cambiar una sola cosa** | Por ejemplo, reescribes la medida |
| 4. **Volver a medir y comprobar** | El tiempo baja **y el resultado sigue siendo el mismo** (252) |

En Power BI, la herramienta es el **Analizador de rendimiento**. Para cada visual separa el tiempo en partes:

| Parte | Qué mide |
| --- | --- |
| **Consulta DAX** | Lo que tarda el motor en calcular las medidas del visual |
| **Presentación del objeto visual** | Lo que tarda en dibujarse |
| **Otros** | Lo que el visual espera mientras otros visuales terminan |

Si lo que más tarda es la **Consulta DAX**, el problema suele estar en la medida.

**El patrón costoso de este ejercicio:** un iterador como `SUMX` que llama a `CALCULATE` en **cada fila**. `CALCULATE` dentro de un iterador convierte la fila actual en un filtro. A esto se le llama **transición de contexto**, y con 500,000 filas obliga a repetir el cálculo 500,000 veces. La versión directa, `CALCULATE` con un filtro sobre la columna, la resuelve el motor de una sola vez. No necesitas dominar la transición de contexto ahora: solo vas a **medir** su costo.

**Por qué importa en equipos reales:** un tablero que tarda 10 segundos en responder a cada clic deja de usarse. Y «lo optimicé» sin una medición de antes y después no se puede comprobar. En los equipos se pide la evidencia: qué visual, cuánto tardaba, qué cambió y cuánto tarda ahora.

**Términos nuevos:**
- **Analizador de rendimiento:** panel de Power BI que registra, para cada visual, cuánto tardan su consulta DAX, su presentación y la espera.
- **Línea base:** la medición de antes del cambio, contra la que se compara la mejora.
- **Mediana de varias mediciones:** se mide varias veces y se toma el valor de en medio, porque una sola medición puede salir alta o baja por casualidad, por ejemplo la primera vez, cuando nada está en caché.
- **Transición de contexto:** cuando `CALCULATE` se usa dentro de un iterador, convierte la fila actual en un filtro. Es correcta, pero cara si se repite en muchas filas.

## Herramientas nuevas (Power BI en español)

| Dónde | Qué hace |
| --- | --- |
| Pestaña **Optimizar > Analizador de rendimiento** (en versiones anteriores, **Vista > Analizador de rendimiento**) | Abre el panel |
| **Iniciar grabación** y después **Actualizar objetos visuales** | Vuelve a calcular todos los visuales de la página y registra los tiempos |
| La flecha junto al nombre de cada visual | Muestra el detalle: Consulta DAX, Presentación del objeto visual y Otros, en milisegundos (ms) |
| **Borrar** | Limpia la lista antes de una nueva medición |
| **Detener** | Termina la grabación |

Los nombres exactos de las columnas pueden variar un poco según la versión. En inglés son *DAX query*, *Visual display* y *Other*.

**Función DAX nueva:** `SUMX(tabla, expresión)` recorre la tabla fila por fila, calcula la expresión en cada una y suma los resultados. Es un **iterador**, la versión fila por fila de `SUM`.

## Ejemplo (otros datos)

Usa la biblioteca del 247, [`247_ej_sucursales.csv`](247_ej_sucursales.csv), con la medida `Préstamos = SUM(sucursales[prestamos])` del ejemplo del 247. No se entrega.

1. Crea dos medidas que dan el mismo resultado:

   ```text
   Préstamos con meta (lento) = SUMX(sucursales, IF(CALCULATE(SUM(sucursales[meta])) > 0, sucursales[prestamos]))
   Préstamos con meta = CALCULATE([Préstamos], sucursales[meta] > 0)
   ```

   - La lenta recorre cada sucursal y, en cada una, `CALCULATE` convierte la fila en filtro para sumar su meta. Si la meta es mayor que 0, suma sus préstamos.
   - La directa filtra la columna `meta` una sola vez.
2. Pon cada medida en una **Tarjeta**. Las dos muestran **48**: centro 30 más sur 18, porque norte no tiene meta.
3. Abre **Optimizar > Analizador de rendimiento**, haz clic en **Iniciar grabación** y después en **Actualizar objetos visuales**.
4. Expande cada tarjeta y lee su **Consulta DAX**. Con 3 filas, las dos tardan apenas unos milisegundos, y la diferencia es ruido. El costo de la transición de contexto **solo aparece con volumen**. Eso es lo que vas a medir en la práctica.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| 500,000 ventas de práctica, de enero al 20 de noviembre de 2026 (preparadas por el docente, **no se modifican**) | `Unidad 10/` | `253_ventas_grandes.csv` |
| Tu informe | `Unidad 10/` | `253_rendimiento.pbix` |
| Tu script de control | `Unidad 10/` | `253_control.py` |
| Tus mediciones y conclusión | `Unidad 10/` | `253_rendimiento.md` |

El CSV pesa unos 14 MB. Es de práctica: **no lo subas a GitHub**.

Este es un **informe nuevo**.

**Paso 1. Modelo y medidas.**
1. Carga `253_ventas_grandes.csv` y renombra la tabla a `ventas`. En Power Query, revisa los tipos:
   - `ticket_id` e `importe`: Número entero;
   - `fecha`: Fecha;
   - `canal`: Texto.
2. Desactiva **Fecha y hora automáticas** (242).
3. Crea las medidas:

   ```text
   Ventas altas (lento) = SUMX(ventas, IF(CALCULATE(SUM(ventas[importe])) > 500, ventas[importe]))
   Ventas altas = CALCULATE(SUM(ventas[importe]), ventas[importe] > 500)
   ```

   Dales formato de número entero con separador de miles.
4. Pon cada medida en una **Tarjeta**, en la misma página. Anota en `253_rendimiento.md` qué muestra cada una.

**Paso 2. Medir antes y después.**
1. Abre el **Analizador de rendimiento**, haz clic en **Iniciar grabación** y después en **Actualizar objetos visuales**.
2. Anota la **Consulta DAX** en ms de cada tarjeta. Haz clic en **Borrar** y repite hasta tener **3 mediciones** de cada una.
3. En `253_rendimiento.md`, arma una tabla:
   - `Medida | Medición 1 | Medición 2 | Medición 3 | Mediana (ms)`;
   - después, calcula cuántas veces más rápida es la versión directa: mediana lenta / mediana directa.
4. Si alguna medición tarda varios segundos, espera a que termine. Es parte de lo que estás midiendo.

**Paso 3. Comprobar y concluir.**
1. En `253_control.py`, con el mismo método del 252, calcula con una consulta SQL la suma de `importe` donde `importe > 500`, y también cuántas filas cumplen. Compárala con las dos tarjetas.
2. Escribe una conclusión de dos o tres frases con:
   - qué medida es la costosa;
   - cuánto mejoró, en ms y en veces, con la mediana;
   - por qué el resultado del cambio es confiable: pista, el 252.
3. Guarda el informe.

**Criterios de comprobación:**
- las dos tarjetas muestran **197,393,977**;
- el script de control da 197,393,977, con **263,054** filas mayores a 500, y carga 500,000 filas;
- hay 3 mediciones por medida, con su mediana;
- la conclusión dice cuál es la costosa y cuánto mejoró, con números medidos por ti;
- si en tu computadora la diferencia sale pequeña, lo reportas tal como salió y no lo ajustas a lo esperado;
- `253_ventas_grandes.csv` sigue sin cambios.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué se mide 3 veces y se usa la mediana, y no una sola medición?
2. Si un visual tarda mucho en **Presentación del objeto visual** pero poco en **Consulta DAX**, ¿conviene reescribir la medida? ¿Qué cambiarías?
3. ¿Por qué no basta con que la medida nueva sea más rápida para aceptar el cambio?

**Lo que repasas:**
- medir antes y después, como con `EXPLAIN ANALYZE` (Unidad 9);
- `CALCULATE` con filtro sobre una columna (246);
- Fecha y hora automáticas (242);
- consulta de control con SQLite desde Python (252).
