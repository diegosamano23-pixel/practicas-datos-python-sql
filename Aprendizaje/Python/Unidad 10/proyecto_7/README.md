# Proyecto 7. Tablero de ventas y margen: Papelería Tres Puntos

Proyecto personal de aprendizaje de la Unidad 10 (Business Intelligence y Power BI). Es un tablero de una página en Power BI Desktop para una empresa **ficticia**, y sus cifras se comprueban con un script de Python que usa SQL (SQLite) sobre los mismos datos.

## Qué resuelve y para quién

**Usuaria:** Laura, gerente (persona usuaria ficticia) de una papelería con tres sucursales (Centro, Norte y Sur) y venta en línea. Antes de cada junta necesita saber en pocos minutos:

1. cuánto se vende cada mes;
2. qué sucursal vende más y cuál deja más margen bruto;
3. si está creciendo la venta en línea;
4. cuánto se gasta por compra;
5. dónde bajaron las ventas en junio;
6. todo en una sola página, con pocos clics.

Cada petición se convirtió en una pregunta de negocio y en una ficha de métrica, con su fórmula y su valor de control, antes de construir el tablero. El proceso está en [256_requerimientos.md](256_requerimientos.md).

## Datos

- **Ficticios.** El docente los generó con [`datos/generar_datos_docente.py`](datos/generar_datos_docente.py), con semilla fija, así que siempre producen los mismos archivos.
- **Periodo:** del 2025-12-01 al 2026-11-30 (12 meses).
- **Sin datos personales:** no hay clientes, empleados ni contraseñas.
- **Archivos en `datos/`:**

| Archivo | Contenido | Filas |
| --- | --- | --- |
| `ventas.csv` | Una fila por línea de ticket: ticket, línea, fecha, sucursal, canal, producto, cantidad y precio | 13,619 |
| `productos.csv` | 17 productos con categoría, precio de lista y costo unitario | 17 |
| `sucursales.csv` | 3 sucursales con fecha de apertura | 3 |
| `calendario.csv` | Un día por fila, con año, mes y `anio_mes` | 365 |

La descripción de cada columna, el grano, las llaves y las medidas DAX están en el [diccionario de datos](259_diccionario.md).

## Archivos del proyecto

| Archivo | Para qué sirve |
| --- | --- |
| [256_requerimientos.md](256_requerimientos.md) | Peticiones de Laura, preguntas de negocio, fichas de métrica, boceto y fuera de alcance |
| [256_control.py](256_control.py) | Perfil de los datos y valores de control de noviembre |
| `257_tablero.pbix` | Primera versión del tablero (antes de la solicitud de cambio) |
| [257_control.py](257_control.py) y [257_construccion.md](257_construccion.md) | Control de las medidas y tabla de comparación Power BI contra script |
| [258_control.py](258_control.py) y [258_hallazgos.md](258_hallazgos.md) | Evidencia y hallazgos con resumen ejecutivo y límites |
| `259_tablero.pbix` | **Versión vigente** del tablero |
| [259_control.py](259_control.py) | Control del margen por canal (solicitud de cambio) |
| [259_entrega.md](259_entrega.md) | Solicitud de cambio, análisis de impacto y nota para Laura |
| [259_diccionario.md](259_diccionario.md) | Diccionario de datos y medidas |
| `capturas/` | Imágenes del tablero |

## Cómo abrir el tablero en otra computadora

Requisito: **Power BI Desktop** (gratuito). El tablero carga los CSV desde una carpeta definida en el parámetro `carpeta_datos`. Si la ruta no existe en tu computadora, la actualización falla. Para corregirla:

1. Abre `259_tablero.pbix`.
2. Ve a **Inicio > Transformar datos > Editar parámetros** (o, dentro de Power Query, **Administrar parámetros**).
3. Cambia `carpeta_datos` por la ruta completa de la carpeta `datos` de este proyecto en tu equipo, **terminada en `\`**. Por ejemplo: `D:\proyectos\proyecto_7\datos\`.
4. Aplica los cambios y da **Inicio > Actualizar**.
5. Comprueba una cifra: sin filtros, la tarjeta `Ventas` debe mostrar 2,514,459.

## Cómo verificar las cifras

Requisito: Python 3 con pandas (`python -m pip install pandas`). `sqlite3` viene incluido en Python.

Desde la carpeta `proyecto_7`:

```powershell
python 259_control.py
```

Los scripts localizan `datos/` a partir de su propia ubicación (`Path(__file__)`), así que también funcionan si se ejecutan desde otra carpeta con la ruta completa del script.

**Cifras esperadas sin filtros (año completo):**

| Medida | Valor |
| --- | --- |
| Ventas | 2,514,459 |
| Margen bruto | 969,706 |
| Margen bruto % | 38.57 % |
| Tickets | 7,380 |
| Ticket promedio | 340.71 |
| Participación en línea % | 17.20 % |
| Datos hasta | 2026-11-30 |

**Con Mes = `2026-11`:** Ventas 220,162; Margen bruto 83,287 (37.83 %); Tickets 661; Ticket promedio 333.07; Participación en línea 20.00 %; Var. % contra octubre 2.67 %.

**Margen bruto por canal:**

| Canal | Año | Noviembre 2026 |
| --- | --- | --- |
| En línea | 163,839 (37.88 %) | 17,093 (38.81 %) |
| Mostrador | 805,867 (38.71 %) | 66,194 (37.58 %) |

## Capturas

Sin filtros:

![Tablero de Papelería Tres Puntos sin filtros: tarjetas del año, evolución mensual, sucursales y categorías por canal](capturas/259_sin_filtros.png)

Con Mes = `2026-11`:

![Tablero de Papelería Tres Puntos filtrado en noviembre de 2026](capturas/259_noviembre.png)

## Hallazgos principales

Resumen de [258_hallazgos.md](258_hallazgos.md):

- **Venta en línea al alza.** Pasó de 68,478 (11.53 % de las ventas) en dic 2025–feb 2026 a 143,427 (21.56 %) en sep–nov 2026. Conviene **evaluar** invertir más en el canal, considerando sus costos y su retorno, que no están en los datos.
- **Categorías: volumen no es lo mismo que margen.** Oficina vende más (40.25 % de las ventas), pero tiene el menor margen bruto % (28.24 %). Servicios tiene el mayor (68.55 %) con 5.39 % de las ventas.
- **Caída de junio concentrada en tickets.** Las ventas bajaron 21.48 % contra mayo (194,673 → 152,852), sobre todo por menos tickets (−19.96 %); el ticket promedio casi no cambió (−1.90 %). Bajaron las tres sucursales, los dos canales y las cuatro categorías.

Los datos muestran **qué, cuánto y dónde**, no **por qué**. Las posibles causas se registran como hipótesis, junto con el dato que haría falta para comprobarlas.

## Límites y fuera de alcance

- **Comparación contra el año pasado:** no se puede hacer, porque el histórico empieza el 2025-12-01.
- **Gasto por cliente individual:** no hay identificador de cliente; el tablero muestra el gasto por ticket (ticket promedio).
- **Causas de la caída de junio:** no hay datos de operación, inventario ni factores externos.
- **Ganancia neta:** el margen bruto es ventas menos el costo de lo vendido (con el costo unitario del catálogo). No descuenta sueldos, renta, envíos ni otros gastos.
- **Costos de envío:** no existen en los datos (ver la solicitud de cambio).

## Solicitud de cambio

Antes de la junta, Laura pidió dos cosas:

1. **Comparar el margen de la venta en línea con el del mostrador.** Clasificación: **Sí**. Se agregó una tabla por canal en la misma página, sin medidas nuevas, y se controla con `259_control.py`. Resultado: margen bruto parecido en los dos canales (37.88 % en línea y 38.71 % en mostrador en el año).
2. **El margen descontando lo que cuestan los envíos.** Clasificación: **No**. No hay datos de costo de envío, y estimarlo daría un margen sin respaldo. Se propuso registrar el costo real de envío por pedido.

La clasificación, el análisis de impacto y la nota para Laura están en [259_entrega.md](259_entrega.md).

## Herramientas y conceptos aplicados

- **Power BI Desktop:**
  - Power Query con un parámetro de carpeta;
  - modelo en estrella con calendario marcado como tabla de fechas;
  - DAX: `SUMX`, `RELATED`, `DIVIDE`, `CALCULATE`, `DISTINCTCOUNT` e inteligencia de tiempo;
  - segmentaciones con interacciones editadas.
- **Python:** pandas y SQLite (`JOIN`, `GROUP BY`, `COUNT(DISTINCT ...)`) para los valores de control.
- **Proceso:**
  - requerimientos con fichas de métrica;
  - trazabilidad de cada cifra hasta su control;
  - hallazgos con evidencia y límites;
  - análisis de impacto de una solicitud de cambio.

---

Nota de autoría: Diego hizo el análisis, el tablero, los scripts y los documentos `256`–`259`. Este README lo redactó el docente el 2026-12-03, a petición de Diego, con base en esos archivos, para que Diego lo revise.
