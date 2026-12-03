# Ejercicio 256. Proyecto 7: requerimientos

Empieza el **Proyecto 7**: un tablero de negocio construido de punta a punta en 4 ejercicios.

| Ejercicio | Qué haces |
| --- | --- |
| **256** | Requerimientos: qué pregunta la usuaria, con qué métricas se responde y cómo se verá |
| 257 | Construcción: modelo, medidas, filtros y controles en Power BI |
| 258 | Hallazgos: resumen ejecutivo con evidencia y límites |
| 259 | Entrega y defensa: archivo, capturas, diccionario, README y un cambio de requisito en vivo |

En este ejercicio **todavía no abres Power BI**. Un tablero que se construye sin requerimientos acordados termina respondiendo preguntas que nadie hizo. Por eso primero se escribe qué se va a medir, cómo y para quién.

## La idea (una sola)

Un requerimiento pasa por cuatro pasos antes de convertirse en un visual:

| Paso | Qué produces | Ejemplo |
| --- | --- | --- |
| 1. **Petición** | Lo que dice la usuaria, con sus palabras | «¿Se presta más que antes?» |
| 2. **Pregunta de negocio** | Una pregunta medible, con periodo y perspectiva | «¿Cuántos préstamos hubo por mes, y cómo cambia contra el mes anterior?» |
| 3. **Métrica acordada** | Una **ficha de métrica**: fórmula, grano, filtros, unidad, fuente y límites | `Préstamos = SUM(prestamos[prestamos])` por mes |
| 4. **Visual** | El lugar del boceto donde se responde | Gráfico de líneas mensual |

No toda petición se puede responder con los datos. Parte del trabajo es decir **«esto sí»**, **«esto en parte, y propongo esto otro»** o **«esto no, porque falta tal dato»**, en lugar de inventar una cifra.

**Por qué importa en equipos reales:** la mayoría de los tableros fallidos no fallan por la técnica, sino porque miden algo distinto de lo que la usuaria quería. Por eso los equipos escriben los requerimientos, acuerdan cada métrica con quien la va a usar y dibujan un **boceto** antes de construir. Cambiar un boceto cuesta minutos; cambiar un tablero terminado cuesta días.

**Términos nuevos:**
- **Persona usuaria:** descripción de quién usará el tablero, qué decisiones toma y en qué condiciones lo consulta. Aquí es ficticia.
- **Requerimiento:** una necesidad de la usuaria convertida en algo que el tablero debe responder o cumplir.
- **Pregunta de aclaración:** lo que le preguntas a la usuaria cuando una petición es ambigua, en lugar de suponer.
- **Fuera de alcance:** lo que el tablero **no** va a responder, escrito con su motivo.
- **Boceto (wireframe):** dibujo simple de la página, sin colores ni datos reales, que muestra qué visual va en cada lugar.

Ya conoces la **ficha de métrica** (228 y 232), el **grano** (205), la **fecha de corte visible** (248 y 254) y la **consulta de control** (252): aquí los juntas.

## Herramientas

No hay sintaxis nueva. El script de control usa lo que ya conoces:
- `pd.read_csv` y `merge` para unir ventas con productos (Unidad 5);
- columnas calculadas, filtros por fecha, `sum` y `nunique` (Unidad 6);
- si lo prefieres, SQLite en memoria (252).

`pandas` es **externo** y ya está en el Python que ejecuta tus ejercicios. Para comprobarlo:

```powershell
C:\Python314\python.exe -c "import pandas; print(pandas.__version__)"
```

## Ejemplo (otros datos)

Es la biblioteca del ejemplo del 248, con [`248_ej_prestamos_dia.csv`](../248_ej_prestamos_dia.csv): préstamos por día. No se entrega.

**Persona usuaria:** el coordinador de la biblioteca. Revisa el tablero una vez al mes para decidir si refuerza el personal de mostrador.

**Tabla de peticiones:**

| # | Petición (sus palabras) | Pregunta de negocio | ¿Se responde con los datos? | Propuesta |
| --- | --- | --- | --- | --- |
| 1 | «¿Se presta más que antes?» | ¿Cuántos préstamos hubo por mes, y cuánto cambió contra el mes anterior? | Sí | Línea mensual y tarjeta de variación % |
| 2 | «¿Los lectores están contentos?» | — | **No:** no hay datos de satisfacción | Fuera de alcance; se necesitaría una encuesta |

**Ficha de métrica:**

| Campo | Valor |
| --- | --- |
| Nombre | Préstamos |
| Pregunta | 1 |
| Fórmula | Suma de la columna `prestamos`. DAX: `SUM(prestamos[prestamos])`. SQL: `SUM(prestamos)` |
| Grano de la fuente | Un día por fila, con el número de préstamos de ese día |
| Filtros por defecto | Mes completo |
| Unidad y formato | Número entero, separador de miles |
| Fuente | `248_ej_prestamos_dia.csv`: `fecha`, `prestamos` |
| Valor de control | Febrero de 2026: 20 (5 + 15), con el script de control |
| Límites | Solo hay días con préstamos; no distingue renovaciones de préstamos nuevos |

**Boceto** (texto; también vale una foto de un dibujo en papel):

```text
+-----------------------------------------------------------+
| Préstamos · Datos hasta: [fecha]          [Mes: fijo]      |
+-------------------+-------------------+-------------------+
| [Préstamos]  (1)  | [Var. % mes] (1)  | [Mes anterior](1) |
+-------------------+-------------------+-------------------+
| Línea: préstamos por mes (1)                              |
+-----------------------------------------------------------+
```

El número entre paréntesis dice qué pregunta responde cada visual.

## Tu práctica (3 pasos)

### Caso: Papelería Tres Puntos (empresa ficticia)

**Persona usuaria:** Laura, gerente de operaciones (ficticia). Tiene 3 sucursales: Centro, Norte y Sur, y además vende en línea. Revisa el tablero **los lunes en su laptop, en unos 5 minutos**, antes de la junta con los encargados de sucursal. Decide a qué sucursal mandar más inventario y si conviene invertir más en la venta en línea.

**Lo que pidió Laura**, con sus palabras:

1. «Quiero saber cuánto vendemos cada mes y si vamos mejor que el año pasado.»
2. «¿Qué sucursal vende más, y cuál nos deja más ganancia?»
3. «¿Está creciendo la venta en línea?»
4. «¿Cuánto gasta cada cliente?»
5. «¿Por qué bajaron tanto las ventas en junio?»
6. «No quiero andar buscando entre muchas páginas ni dando muchos clics.»

**Datos** (preparados por el docente, **no se modifican**), en `Unidad 10/proyecto_7/datos/`:

| Archivo | Columnas | Grano |
| --- | --- | --- |
| `ventas.csv` | `ticket_id`, `linea`, `fecha`, `sucursal_id`, `canal` (Mostrador o En línea), `producto_id`, `cantidad`, `precio_unitario` | Una línea de ticket por fila |
| `productos.csv` | `producto_id`, `producto`, `categoria`, `precio_lista`, `costo_unitario` | Un producto por fila |
| `sucursales.csv` | `sucursal_id`, `sucursal`, `fecha_apertura` | Una sucursal por fila |

`generar_datos_docente.py`, en la misma carpeta, es el script con el que el docente creó los datos. No lo modifiques.

**Tus entregables**, en `Unidad 10/proyecto_7/`:

| Qué | Nombre |
| --- | --- |
| Script de control | `256_control.py` |
| Requerimientos, fichas y boceto | `256_requerimientos.md` |
| Boceto en imagen (opcional, si lo dibujas en papel) | `256_boceto.png` o `.jpg` |

**Paso 1. Conocer los datos.**
En `256_control.py`, carga los tres CSV e imprime:
- las filas de cada archivo;
- la fecha mínima y máxima de `ventas`;
- cuántos valores nulos hay;
- los valores distintos de `canal` y de `categoria`.

Anota en `256_requerimientos.md` qué periodo cubren los datos y qué datos **no** existen y Laura podría esperar. Pista: busca un identificador de cliente.

**Paso 2. Peticiones, preguntas y fichas.**
1. Haz la **tabla de peticiones** para las 6 peticiones de Laura, con las columnas del ejemplo. Para cada una:
   - decide **Sí**, **En parte** o **No**, y escribe el motivo con base en el paso 1;
   - si es «En parte» o «No», escribe tu **propuesta**: qué sí puedes mostrar;
   - la petición 6 no es una pregunta sino una **restricción de diseño**: escribe cómo la cumplirás.
2. Escribe al menos **2 preguntas de aclaración** para Laura, sobre lo que no esté claro. Te contesto como Laura en la revisión.
3. Escribe una **ficha de métrica** para al menos **4 métricas**:
   - `Ventas`;
   - `Margen bruto %`;
   - `Ticket promedio`;
   - `Participación en línea %`.

   Usa los campos del ejemplo. En **Fórmula**, escríbela en palabras y como medida DAX tentativa; la vas a construir en el 257. En **Límites**, piensa qué supone `costo_unitario`: ¿es el costo de cada venta o un costo del catálogo?
4. En `256_control.py`, calcula el **valor de control de noviembre de 2026** de cada métrica y anótalo en su ficha. Un ticket puede tener varias líneas: piensa qué contar para el ticket promedio.

**Paso 3. Boceto.**
Dibuja **una sola página**, en texto como el ejemplo o en papel con foto. Debe tener:
- al menos **3 tarjetas** de indicadores;
- **dos perspectivas**: por ejemplo, sucursal y categoría, o sucursal y canal;
- **análisis temporal** por mes;
- la **fecha de corte** visible (254);
- qué filtros quedan fijos y cuáles puede mover Laura (251).

Marca en cada visual el número de la petición que responde, y escribe al final qué queda **fuera de alcance**.

**Criterios de comprobación:**
- el script carga 13,619 líneas de venta, 17 productos y 3 sucursales, del 2025-12-01 al 2026-11-30, sin nulos;
- valores de control de noviembre de 2026:
  - `Ventas` 220,162;
  - `Margen bruto %` 37.83 %;
  - 661 tickets;
  - `Ticket promedio` 333.07;
  - `Participación en línea %` 20.00 %;
- las peticiones 1, 4 y 5 **no** están marcadas como «Sí» sin más, y cada una tiene motivo y propuesta;
- cada ficha tiene fórmula, grano, filtros, unidad, fuente, valor de control y límites;
- el boceto es de una página, cumple las cinco condiciones y cada visual está ligado a una petición;
- los archivos de `datos/` siguen sin cambios.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué conviene acordar la ficha de métrica con Laura **antes** de construir el tablero?
2. Laura pidió compararse con el año pasado. ¿Qué le respondiste, y por qué no conviene inventar o aproximar esa comparación?
3. Sobre la caída de junio, ¿qué **sí** puede mostrar el tablero y qué **no** puede afirmar?

**Lo que repasas:**
- ficha de métrica y KPI (228 y 232);
- grano (205);
- `merge` y agregaciones con pandas (Unidades 5 y 6);
- consulta de control (252);
- variación contra el mes anterior (249);
- filtros fijos y movibles (251);
- fecha de corte (254).
