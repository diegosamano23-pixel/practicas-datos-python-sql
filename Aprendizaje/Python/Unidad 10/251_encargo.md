# Ejercicio 251. Interacciones del reporte

Tu página `Resumen` del 250 ya se lee bien. Pero la gerente no solo la va a **leer**: va a hacer clic. Si hace clic en la barra de web, ¿qué cambia en las tarjetas? ¿Puede mover la segmentación de días y comparar el 1 al 30 de noviembre contra octubre completo? En este ejercicio decides **qué puede cambiar el usuario y qué no**, y compruebas que las cifras sigan siendo correctas.

## La idea (una sola)

En una página de Power BI, un clic en un visual **filtra a los demás**: es el contexto de filtro del 245, pero puesto por el usuario. Tú controlas tres cosas:

| Control | Qué decide | Dónde |
| --- | --- | --- |
| **Interacciones entre visuales** | Si un clic en un visual **filtra**, **resalta** o **no afecta** a otro | **Formato > Editar interacciones** |
| **Segmentación** frente a **filtro de página** | Si el usuario puede cambiar el filtro (segmentación visible) o el filtro queda fijo (panel de filtros) | Panel **Filtros** |
| **Navegación** | Cómo pasa el usuario de una página a otra | **Insertar > Botones > Navegador** |

**La regla:** el usuario solo debe poder cambiar lo que **no rompe** la comparación. Si el periodo está incompleto (248), mover libremente los días puede producir una comparación injusta. Por eso conviene fijarlos como filtro de página.

**Por qué importa en equipos reales:** muchos errores de lectura vienen de un clic que nadie notó: una barra seleccionada que dejó todas las tarjetas filtradas por un canal. Por eso, quien diseña la página documenta qué filtra a qué.

**Términos nuevos:**
- **Filtro cruzado:** al hacer clic en un elemento de un visual, los demás visuales se filtran a ese elemento.
- **Resaltado cruzado:** el visual destino muestra el total en tono claro y la parte seleccionada en tono fuerte. Solo lo admiten algunos visuales, como las barras.
- **Filtro de página:** un filtro del panel Filtros que aplica a todos los visuales de la página. El usuario puede verlo, y se puede bloquear para que no lo cambie.
- **Navegador de páginas:** un grupo de botones que lleva a cada página del informe.

## Herramientas nuevas (Power BI en español)

| Dónde | Qué hace |
| --- | --- |
| Selecciona un visual > **Formato > Editar interacciones** | Sobre cada otro visual aparecen íconos: **Filtrar** (embudo), **Resaltar** (gráfico) y **Ninguno** (círculo tachado) |
| Panel **Filtros > Filtros en esta página** | Arrastra un campo, elige los valores. El **candado** impide que el usuario lo cambie y el **ojo** lo oculta |
| **Insertar > Botones > Navegador > Navegador de páginas** | Botones automáticos, uno por página visible |
| Clic derecho en la pestaña de una página > **Ocultar página** | La página sigue en el archivo, pero no aparece en el navegador |
| **Ctrl + clic** en un botón, mientras editas | Prueba el botón sin salir del modo de edición |

## Ejemplo (otros datos)

Usa el informe del ejemplo del 241: préstamos, socios y libros. No se entrega.

1. Ten la **Tabla** con `nombre` y el recuento de `prestamo_id`: Ana 2, Luis 2, Marta 1.
2. Agrega un **Gráfico de barras agrupadas** con `genero` y el recuento de `prestamo_id`: Cuento 2, Novela 3.
3. **Filtro cruzado:** haz clic en la barra **Novela**. La tabla cambia a Ana 1, Luis 1, Marta 1 (lo predijiste en el 245). Haz clic otra vez en la barra para quitar la selección.
4. **Editar interacciones:** selecciona el gráfico de barras, ve a **Formato > Editar interacciones** y, sobre la tabla, elige **Ninguno**. Haz clic en Novela: la tabla ya no cambia.
5. **Filtro de página:** en el panel Filtros, arrastra `genero` a **Filtros en esta página**, elige solo Cuento y cierra el **candado**. Toda la página muestra solo cuentos, y el usuario no puede quitar ese filtro.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Tu informe | `Unidad 10/` | `251_interacciones.pbix` |
| La página exportada | `Unidad 10/` | `251_resumen.pdf` |
| Tus predicciones y decisiones | `Unidad 10/` | `251_interacciones.md` |

Abre tu `250_tablero.pbix` y guárdalo de inmediato como `251_interacciones.pbix`. Trabaja en la página `Resumen`.

**Antes de empezar, aplica las mejoras del 250:**
- en la tarjeta de `Ventas mes anterior`, pon las unidades de visualización en **Ninguno**, para que muestre `$5,360` y no `$5.36 mil`;
- en las tres tarjetas, quita `nombre_mes` del campo de categoría, para que desaparezca el «noviembre» vertical;
- en el gráfico de líneas, ve a **Formato > Objeto visual > Líneas > Interpolación** y elige **Lineal**. La línea suavizada inventa curvas entre un día y otro.

**Paso 1. Predice el filtro cruzado.**
1. En `251_interacciones.md`, **predice** qué mostrarán las tres tarjetas y el gráfico de líneas si la gerente hace clic en la barra **web** del gráfico de barras.
2. Haz clic y compara. Anota si cada visual se **filtró** o se **resaltó**.
3. Quita la selección.

**Paso 2. Decide las interacciones y los filtros fijos.**
1. Decide si el gráfico de líneas debe filtrarse por canal al hacer clic en una barra, o no. Configúralo con **Editar interacciones** y justifica tu decisión en una frase.
2. Mueve los filtros de periodo al panel Filtros:
   - en **Filtros en esta página**, agrega `nombre_mes` = noviembre y `dia` del 1 al 20, y **bloquéalos** con el candado;
   - borra las dos segmentaciones de la página.
3. En una o dos frases, explica por qué el periodo debe quedar fijo en este tablero y no en una segmentación que la gerente pueda mover.

**Paso 3. Navegación y entrega.**
1. Renombra `Página 1` como `Comprobación` y **ocúltala**: es tu página de trabajo, no es para la gerente.
2. Inserta un **Navegador de páginas** en `Resumen`. Anota qué páginas aparecen en él.
3. Exporta `Resumen` como `251_resumen.pdf`, **sin ninguna barra seleccionada**, y guarda el informe.

**Criterios de comprobación:**
- predicción del clic en web: `Ventas` $2,115, `Ventas mes anterior` $2,235, `Variación` −$120 y `Variación %` −5.37 %;
- en el PDF: las tarjetas muestran `$5,250`, `$5,360`, `($110)` y `-2.05%`, sin «noviembre» vertical ni «mil»;
- en el PDF no hay segmentaciones, y la fecha de corte sigue visible;
- el gráfico de líneas es lineal;
- `Comprobación` está oculta y no aparece en el navegador;
- tus decisiones de interacción están justificadas.

Al terminar, **guarda y cierra Power BI** antes de avisarme.

## Preguntas de comprensión (una o dos frases)

1. ¿Qué diferencia hay entre filtrar y resaltar? ¿Por qué una tarjeta no puede resaltar?
2. Si la gerente hace clic en web, exporta la página y la manda por correo sin darse cuenta, ¿qué error podría cometer quien la lea? ¿Qué elemento de tu página lo evitaría?
3. ¿Cuándo conviene una segmentación que el usuario puede mover, y cuándo un filtro de página bloqueado? Da un ejemplo de cada uno con tus datos.

**Lo que repasas:**
- contexto de filtro y segmentaciones (245);
- periodo incompleto y mismo tramo (248);
- diseño visual y formato de unidades (250).
