# Ejercicio 259. Proyecto 7: entrega y defensa

Es el último ejercicio de la Unidad 10. Tu tablero ya funciona y tus hallazgos están escritos. Ahora toca **entregarlo**, de modo que otra persona pueda abrirlo, entenderlo y comprobarlo sin ti, y **defenderlo**: responder de dónde sale cada número y qué pasa cuando Laura pide algo nuevo a última hora.

## La idea (una sola)

Antes de la junta, Laura te escribe:

> «Me gustó mucho. Antes de la junta agrégame dos cosas: quiero ver si la venta en línea nos deja el mismo margen que el mostrador, y quiero el margen ya descontando lo que nos cuestan los envíos.»

Eso es una **solicitud de cambio**. El error típico es abrir Power BI y empezar a mover cosas. Antes hay que hacer un **análisis de impacto**: revisar qué partes del proyecto toca el cambio y si los datos alcanzan para hacerlo.

| Paso | Pregunta | Con qué lo respondes |
| --- | --- | --- |
| 1. Clasificar | ¿Se puede hacer con los datos? **Sí / En parte / No** (256) | Las columnas de `datos/` |
| 2. Revisar el impacto | ¿Qué cambia: fichas, medidas, visuales, interacciones, control, hallazgos, README? | Tu proyecto, pieza por pieza |
| 3. Hacer y comprobar | Lo que sí se puede, con su valor de control | Power BI y tu script |
| 4. Responder | Lo que no se puede: qué dato falta y qué propones | Una nota para Laura |

**Por qué importa en equipos reales:** un cambio pequeño en apariencia puede romper una medida, una interacción o una cifra del README. El análisis de impacto evita sorpresas. También evita inventar un número cuando faltan datos, por ejemplo un «costo de envío promedio» que nadie midió.

**Términos nuevos:**
- **Solicitud de cambio:** una petición nueva o modificada después de acordar los requisitos. Se registra, se clasifica y se responde; no se aplica a ciegas.
- **Análisis de impacto:** la lista de qué partes del proyecto cambian por una solicitud, y cómo se comprueba que lo demás sigue igual.

**Lo que ya conoces y vuelves a usar:**
- **README** (Unidades 4, 6 y 9): explica qué es el proyecto, cómo se abre o ejecuta y qué resultados esperar.
- **Diccionario de datos** (Unidad 6): describe cada campo con su tipo, significado y reglas.
- **Proyecto reproducible** (Unidad 9): otra persona lo vuelve a ejecutar con las instrucciones escritas y obtiene las mismas cifras.

## Herramientas

| Qué | Cómo |
| --- | --- |
| Copia del tablero | En Power BI Desktop: **Archivo > Guardar como** → `259_tablero.pbix`. Así `257_tablero.pbix` queda intacto como evidencia. |
| Captura de pantalla | **Win + Mayús + S** (Recortes): seleccionas el área y das clic en la notificación. En la ventana de Recortes, usa el ícono de disquete (**Guardar como**) o **Ctrl + S** y elige PNG. |
| Imagen en Markdown (nuevo) | `![texto alternativo](ruta/archivo.png)`. El texto alternativo describe la imagen. La ruta es **relativa** a la carpeta del `.md`. GitHub y VS Code la muestran como imagen. |

No hay paquetes nuevos: pandas ya está instalado en tu Python (`C:\Python314\python.exe`).

## Ejemplo (otros datos)

Biblioteca de `257_ej/`. El bibliotecario pide: «Quiero ver el promedio de días de retraso por libro, y también cuántos libros nunca se devolvieron.»

**Clasificación:**
- Promedio de días por libro: **Sí**, porque `retrasos.csv` tiene `dias` y `libro_id`.
- Libros nunca devueltos: **No**. `retrasos.csv` solo registra los libros devueltos tarde; no hay registro de préstamos ni de libros pendientes. Se propone pedir el registro de préstamos con fecha de devolución.

**Análisis de impacto:**

| Elemento | ¿Cambia? | Qué cambia |
| --- | --- | --- |
| Fichas | Sí | Ficha nueva «Días de retraso promedio» |
| Medidas | Sí | `Días promedio = AVERAGE(retrasos[dias])` |
| Visuales | Sí | Columna nueva en la tabla por título |
| Medidas existentes | No | `Multas` sigue en 43; se comprueba |
| Control | Sí | Valor nuevo en el script |

**Control** (ejecutable desde la carpeta `257_ej`):

```python
import pandas as pd

libros = pd.read_csv("libros.csv")
retrasos = pd.read_csv("retrasos.csv")
m = retrasos.merge(libros, on="libro_id")

print(m.groupby("titulo")["dias"].mean())   # Atlas 1.0, Novela 2.5, Revista 4.0
print(m["dias"].mean())                       # 2.5 (total)
```

**Imagen en un README** (fragmento; requiere que exista `capturas/multas.png` junto al README):

```markdown
![Tabla de multas por título, sin filtros](capturas/multas.png)
```

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Datos (**no se modifican**) | `proyecto_7/datos/` | los 4 CSV |
| Tablero con el cambio | `proyecto_7/` | `259_tablero.pbix` (Guardar como desde el 257) |
| Script de control | `proyecto_7/` | `259_control.py` |
| Cambio de requisito | `proyecto_7/` | `259_entrega.md` |
| Diccionario de datos | `proyecto_7/` | `259_diccionario.md` |
| Capturas | `proyecto_7/capturas/` | `259_sin_filtros.png` y `259_noviembre.png` |
| README del proyecto | `proyecto_7/` | `README.md` |

**Paso 1. Solicitud de cambio.**
1. En `259_entrega.md`, copia la solicitud de Laura tal cual. Clasifica cada una de sus dos partes como Sí, En parte o No, y di por qué con las columnas de `datos/`.
2. Haz la tabla de análisis de impacto (`Elemento | ¿Cambia? | Qué cambia`), con al menos estas filas: fichas, medidas, visuales, interacciones y segmentaciones, control, hallazgos y README.
3. Haz lo que sí se puede:
   - en `259_tablero.pbix`, muestra el `Margen bruto %` por canal. Decide **dónde** con tu boceto y la petición 6 (una página, pocos clics), y explica la decisión en una línea;
   - en `259_control.py`, calcula margen bruto y margen bruto % por canal, del año y de noviembre;
   - agrega una tabla de control (`Medida | Filtro | Power BI | Control | ¿Coincide?`) con el canal y comprueba que `Margen bruto %` sin filtros sigue en 38.57 %.
4. Escribe la nota para Laura sobre la parte que no se puede hacer: qué dato falta y qué le propones. No inventes un costo de envío.

**Paso 2. Diccionario y capturas.**
1. En `259_diccionario.md`:
   - una tabla por cada archivo de `datos/`, con `Columna | Tipo | Significado | Ejemplo`. Di el **grano** de `ventas` (qué representa una fila) y cuáles son las llaves;
   - una tabla de medidas: `Medida | Fórmula DAX | Formato | Valor de control (año)`.
2. Toma dos capturas de la página y guárdalas en `proyecto_7/capturas/`:
   - `259_sin_filtros.png`, sin selecciones;
   - `259_noviembre.png`, con Mes = `2026-11`.

**Paso 3. README y prueba de reproducción.**
1. Escribe `proyecto_7/README.md` con estas secciones:
   - qué resuelve y para quién;
   - los datos: ficticios, generados por el docente con `datos/generar_datos_docente.py`, periodo y sin datos personales;
   - archivos: una tabla con cada archivo y para qué sirve;
   - cómo abrir el tablero en otra computadora: el parámetro `carpeta_datos` y **Actualizar**;
   - cómo verificar: el comando del script y las cifras esperadas sin filtros;
   - capturas: las dos imágenes con `![...](capturas/...)`;
   - hallazgos principales: tu resumen ejecutivo y el enlace a `258_hallazgos.md`;
   - límites y fuera de alcance;
   - el cambio de requisito, con el enlace a `259_entrega.md`.
2. Prueba de reproducción: ejecuta `259_control.py` desde **otra carpeta** (por ejemplo, la raíz del proyecto) y comprueba que da las mismas cifras. Luego abre `259_tablero.pbix`, da **Actualizar** y comprueba una tarjeta.
3. Guarda y cierra Power BI antes de avisarme.

**Criterios de comprobación:**
- **Clasificación:** margen por canal = Sí; margen descontando envíos = No (no hay datos de envíos), con nota y propuesta.
- **Margen por canal, año:**
  - En línea 163,839 (37.88 %);
  - Mostrador 805,867 (38.71 %);
  - la suma da 969,706 y el total sigue en 38.57 %.
- **Margen por canal, noviembre:**
  - En línea 17,093 (38.81 %);
  - Mostrador 66,194 (37.58 %);
  - la suma da 83,287.
- **Análisis de impacto:** las filas pedidas, y se comprueba que las medidas existentes no cambiaron.
- **Diccionario:** las 4 tablas con las 20 columnas, el grano y las llaves, y las medidas con fórmula, formato y control:
  - Ventas 2,514,459;
  - Margen bruto 969,706;
  - Margen bruto % 38.57 %;
  - Tickets 7,380;
  - Ticket promedio 340.71;
  - Participación en línea % 17.20 %;
  - Datos hasta 30/11/2026;
  - Var. % mes anterior en blanco sin mes, y 2.67 % con Mes = `2026-11`.
- **Capturas:** las dos imágenes existen y el README las muestra.
- **README:** todas las secciones; sin contraseñas ni datos personales; dice quién generó los datos.
- **Reproducción:** el script da las mismas cifras ejecutado desde otra carpeta.
- **Intactos:** `257_tablero.pbix` y `datos/` sin cambios.

## Preguntas de defensa (una o dos frases)

1. En la junta, Laura señala la tarjeta de 38.57 % y pregunta: «¿De dónde sale este número y cómo sé que está bien?». Respóndele recorriendo el camino del número.
2. ¿Por qué no hiciste la segunda parte del cambio? ¿Por qué no basta con restar un costo de envío estimado?
3. Otra persona abre tu `259_tablero.pbix` en su computadora y le sale un error al actualizar. ¿Qué falla primero y qué parte de tu README lo resuelve?

**Lo que repasas:**
- clasificación Sí / En parte / No y fuera de alcance (256);
- medidas, interacciones y tabla de control (257);
- hallazgos y límites (258);
- parámetro de carpeta (240) y actualización (254);
- diccionario de datos (Unidad 6);
- README y reproducibilidad (Unidades 4 y 9).
