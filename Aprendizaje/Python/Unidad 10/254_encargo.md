# Ejercicio 254. Actualización y fallos

Un tablero no se construye una sola vez: cada día o cada semana llegan datos nuevos y alguien hace clic en **Actualizar**. Casi siempre funciona. Pero un día el archivo no está donde debía, o alguien cambió el nombre de una columna, y la actualización **falla**. En este ejercicio provocas esos fallos a propósito, ves qué muestra Power BI y los documentas en un **registro de actualización**.

## La idea (una sola)

Una actualización tiene tres resultados posibles, y cada uno se documenta:

| Qué pasa en la fuente | Qué hace Power BI al actualizar | Riesgo |
| --- | --- | --- |
| Llegan filas nuevas con la misma estructura | **Correcta:** las cifras cambian | Ninguno, si se comprueban las cifras (252) |
| El archivo no está: lo movieron o le cambiaron el nombre | **Falla** con un error de origen | El tablero sigue mostrando los **datos anteriores** |
| El archivo está, pero cambió su **esquema**: una columna se llama distinto | **Falla** en el paso de Power Query que usa esa columna | El tablero sigue mostrando los **datos anteriores** |

Lo más importante de la tabla es la última columna. Cuando una actualización falla, Power BI conserva los datos de la última actualización que sí funcionó. Las tarjetas siguen viéndose «bien», y quien no vio el mensaje de error cree que son datos de hoy.

**Por qué importa en equipos reales:** «el tablero no se actualizó y nadie se dio cuenta» es uno de los fallos más comunes en BI. Por eso los equipos llevan un **registro de actualización**, que dice cuándo se actualizó, si funcionó, cuántas filas entraron y qué error hubo. También ponen en el tablero la **fecha de los datos**, para que cualquiera vea si están al día.

**Términos nuevos:**
- **Actualización (refresh):** volver a leer la fuente y recalcular el modelo con los pasos de Power Query.
- **Fuente ausente:** el archivo o la tabla de origen no se encuentra en la ruta configurada.
- **Esquema:** la estructura de una tabla: los nombres de sus columnas y sus tipos. Un **cambio de esquema** rompe los pasos que dependen de esa estructura.
- **Registro de actualización:** una bitácora con la fecha y hora, el cambio en la fuente, el resultado, las filas, el error y la acción tomada.
- **Frescura de los datos:** qué tan recientes son los datos que muestra el tablero, por ejemplo «datos hasta el 5 de diciembre».

## Herramientas nuevas (Power BI en español)

| Dónde | Qué hace |
| --- | --- |
| **Inicio > Actualizar** | Vuelve a leer la fuente y recalcula todo el modelo |
| La ventana de error de la actualización | Muestra el tipo de error y la consulta afectada. **Copia el mensaje** antes de cerrarla |
| **Inicio > Transformar datos**, y en **Pasos aplicados** el paso con un ícono de advertencia | Muestra en qué paso exacto falla la consulta y el mensaje completo |
| Medida `MAX(tabla[fecha])` | La fecha más reciente de los datos cargados: sirve para mostrar la frescura |

Ya conoces el parámetro `carpeta_datos` del 240: aquí lo reutilizas para que la ruta de la fuente esté en un solo lugar.

## Ejemplo (otros datos)

Usa la biblioteca: [`254_ej/prestamos.csv`](254_ej/prestamos.csv), una copia del ejemplo del 248. No se entrega.

1. En un informe nuevo, carga `254_ej/prestamos.csv` y crea `Préstamos = SUM(prestamos[prestamos])`. La tarjeta muestra **50**.
2. Cierra Power Query y, en PowerShell, cambia el nombre del archivo:

   ```powershell
   Rename-Item "<carpeta_del_proyecto>\Aprendizaje\Python\Unidad 10\254_ej\prestamos.csv" "prestamos_x.csv"
   ```

3. En Power BI, haz clic en **Inicio > Actualizar**. Aparece un error que dice que no se encontró el archivo. Cierra el mensaje: **la tarjeta sigue mostrando 50**, aunque la fuente ya no existe.
4. Regresa el nombre original y vuelve a actualizar. Esta vez funciona:

   ```powershell
   Rename-Item "<carpeta_del_proyecto>\Aprendizaje\Python\Unidad 10\254_ej\prestamos_x.csv" "prestamos.csv"
   ```

5. Así se anotaría en el registro:

   | Fecha y hora | Cambio en la fuente | Resultado | Filas | Préstamos | Mensaje de error (resumido) | Acción |
   | --- | --- | --- | --- | --- | --- | --- |
   | 01/12 10:05 | Ninguno, carga inicial | Correcta | 4 | 50 | — | — |
   | 01/12 10:08 | Archivo renombrado | Falló | 4 (anteriores) | 50 (anterior) | No se encontró el archivo | Restaurar el nombre |
   | 01/12 10:10 | Nombre restaurado | Correcta | 4 | 50 | — | — |

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| La fuente que se va a modificar (copia de trabajo) | `Unidad 10/254_datos/` | `ventas.csv` |
| Versiones de la fuente (preparadas por el docente, **no se modifican**) | `Unidad 10/254_versiones/` | `ventas_v1.csv`, `ventas_v2_nuevas_filas.csv`, `ventas_v3_columna_renombrada.csv` |
| Tu informe | `Unidad 10/` | `254_actualizacion.pbix` |
| Tu registro y tus notas | `Unidad 10/` | `254_actualizacion.md` |

Los comandos de PowerShell de este ejercicio suponen que primero te colocas en la carpeta de la unidad:

```powershell
Set-Location "<carpeta_del_proyecto>\Aprendizaje\Python\Unidad 10"
```

**Paso 1. Informe y actualización correcta.**
1. En un informe nuevo, crea el parámetro de texto `carpeta_datos` con la ruta completa de `254_datos\`, terminada en `\`, como en el 240.
2. Carga `ventas.csv` usando `carpeta_datos & "ventas.csv"` en el paso `Origen`. Renombra la tabla a `ventas` y revisa los tipos:
   - `fecha`: Fecha;
   - `canal`: Texto;
   - `importe`: Número entero.
3. Crea tres medidas y ponlas en tarjetas:
   - `Ventas = SUM(ventas[importe])`;
   - `Filas = COUNTROWS(ventas)`;
   - `Datos hasta = MAX(ventas[fecha])`.
4. Anota la primera fila del registro en `254_actualizacion.md`.
5. Simula que llegaron datos del 5 de diciembre:

   ```powershell
   Copy-Item ".\254_versiones\ventas_v2_nuevas_filas.csv" ".\254_datos\ventas.csv" -Force
   ```

6. Haz clic en **Actualizar** y anota la segunda fila del registro.

**Paso 2. Fuente ausente.**
1. Cambia el nombre de la fuente:

   ```powershell
   Rename-Item ".\254_datos\ventas.csv" "ventas_x.csv"
   ```

2. Haz clic en **Actualizar**. Copia el mensaje de error y anota qué muestran las tres tarjetas después de cerrarlo.
3. Regresa el nombre original:

   ```powershell
   Rename-Item ".\254_datos\ventas_x.csv" "ventas.csv"
   ```

4. Haz clic en **Actualizar** y anota las dos filas del registro: la del fallo y la de la corrección.

**Paso 3. Cambio de esquema.**
1. Simula que alguien cambió el nombre de la columna `importe` a `monto`:

   ```powershell
   Copy-Item ".\254_versiones\ventas_v3_columna_renombrada.csv" ".\254_datos\ventas.csv" -Force
   ```

2. Haz clic en **Actualizar**. Copia el mensaje de error.
3. Abre **Transformar datos** y localiza en **Pasos aplicados** el paso que falla. Anota su nombre. **No lo arregles en Power Query.**
4. Restaura la fuente original y actualiza:

   ```powershell
   Copy-Item ".\254_versiones\ventas_v1.csv" ".\254_datos\ventas.csv" -Force
   ```

5. Completa el registro, guarda el informe y escribe dos frases:
   - qué acción tomarías en un equipo real ante un cambio de esquema;
   - a quién avisarías.

**Criterios de comprobación:**
- carga inicial: `Ventas` 1,950, `Filas` 8 y `Datos hasta` 4 de diciembre de 2026;
- con filas nuevas: 2,455, 10 y 5 de diciembre;
- en los dos fallos, las tarjetas conservan los datos anteriores, 2,455 y 10, y el registro lo dice;
- el paso que falla con el cambio de esquema está identificado por su nombre, y el mensaje menciona la columna `importe`;
- después de restaurar: 1,950, 8 y 4 de diciembre;
- el registro tiene al menos 6 filas, con resultado, filas, ventas, mensaje resumido y acción;
- los tres archivos de `254_versiones/` siguen sin cambios.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. Cuando la actualización falló, ¿qué mostraban las tarjetas, y por qué eso es peligroso para la gerente?
2. ¿Por qué el error del cambio de esquema aparece en ese paso de Power Query y no en `Origen`?
3. ¿Qué elemento de tu informe le permitiría a la gerente darse cuenta de que los datos no están al día, aunque nadie le avise del error?

**Lo que repasas:**
- el parámetro `carpeta_datos` y `File.Contents` (240);
- los pasos aplicados y los tipos de Power Query (237 y 238);
- la comprobación de cifras (252);
- la fecha de corte visible en el tablero (248 y 250).
