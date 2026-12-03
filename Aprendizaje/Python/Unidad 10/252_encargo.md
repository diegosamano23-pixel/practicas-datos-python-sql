# Ejercicio 252. Calidad del tablero

Tu página `Resumen` ya está lista para la gerente. Antes de mandarla queda una pregunta: **¿cómo sabes que cada número es correcto?** Que lo calcule Power BI no basta: las medidas, la relación con el calendario y los filtros de página son tuyos y podrían tener un error. En este ejercicio compruebas cada cifra del tablero con una **consulta de control**: una consulta SQL independiente de Power BI que aplica los mismos filtros.

## La idea (una sola)

Una cifra del tablero está verificada cuando una **segunda herramienta**, con **filtros equivalentes**, da el mismo resultado:

| Cifra del tablero | Filtros que la producen | Consulta de control | ¿Coincide? |
| --- | --- | --- | --- |
| Tarjeta `Ventas` | noviembre, días 1–20 | `SUM(importe)` con fecha del 1 al 20 de noviembre | Diferencia = 0 |
| Barra de web, `Ventas mes anterior` | octubre, días 1–20, canal web | `SUM(importe)` con fecha del 1 al 20 de octubre y canal web | Diferencia = 0 |

**Filtros equivalentes** quiere decir que la consulta toma **exactamente las mismas filas** que el visual. Si la consulta suma octubre completo y el tablero suma del 1 al 20, la diferencia no prueba que el tablero esté mal: prueba que **comparaste cosas distintas**. Es lo mismo que en la conciliación del 236: antes de decir quién tiene la razón, se revisa que las dos fuentes cuenten el mismo universo.

**Por qué importa en equipos reales:** antes de publicar un tablero, muchos equipos exigen una **matriz de control**, una tabla que lista cada cifra visible, su consulta de control y el resultado de la comparación. Si un día alguien pregunta «¿de dónde sale este 5,250?», la respuesta ya está escrita y se puede repetir.

**Términos nuevos:**
- **Consulta de control:** una consulta independiente del tablero que recalcula una cifra para comprobarla.
- **Filtros equivalentes:** los filtros de la consulta seleccionan exactamente las mismas filas que el visual.
- **Matriz de control:** la tabla con cada cifra del tablero, su valor, su control, la diferencia y el estado.

## Herramientas nuevas (Python)

Vas a cargar el CSV en una base **SQLite en memoria** y consultarla con SQL desde Python. Ya usaste `sqlite3` en la Unidad 4 y `pd.read_csv` en la Unidad 5. Lo nuevo son dos funciones de pandas:

| Función | Qué recibe | Qué devuelve |
| --- | --- | --- |
| `sqlite3.connect(":memory:")` | El nombre especial `":memory:"` | Una conexión a una base temporal que vive en la memoria y desaparece al cerrarla. **No crea ningún archivo.** |
| `tabla.to_sql("nombre", conexion, index=False)` | El nombre de la tabla nueva y la conexión. `index=False` evita guardar el índice de pandas como columna | Escribe el DataFrame como tabla SQL y devuelve el número de filas escritas |
| `pd.read_sql_query(consulta, conexion)` | Un texto con la consulta SQL y la conexión | Un DataFrame con el resultado |

**Paquetes:** `sqlite3` viene con Python y no se instala. `pandas` es **externo**. Ya lo tienes en el Python que ejecuta tus ejercicios. Para comprobarlo en ese mismo Python:

```powershell
C:\Python314\python.exe -c "import pandas; print(pandas.__version__)"
```

Si mostrara `ModuleNotFoundError`, se instala con:

```powershell
C:\Python314\python.exe -m pip install pandas
```

**Fechas como texto:** en el CSV, `fecha` está escrita como `2026-11-08`. SQLite la guarda como **texto**, y aun así `BETWEEN '2026-11-01' AND '2026-11-20'` funciona, porque las fechas con formato `AAAA-MM-DD` y ceros a la izquierda se ordenan igual como texto que como fecha.

## Ejemplo (otros datos)

Usa la biblioteca del ejemplo del 248, [`248_ej_prestamos_dia.csv`](248_ej_prestamos_dia.csv). Imagina un tablero con la tarjeta «Préstamos del 1 al 10 de febrero: 20» y «Mismo tramo de enero: 10». No se entrega.

```python
import sqlite3
import pandas as pd

prestamos = pd.read_csv("248_ej_prestamos_dia.csv")

conexion = sqlite3.connect(":memory:")
try:
    filas = prestamos.to_sql("prestamos", conexion, index=False)
    print("Filas cargadas:", filas)

    febrero = pd.read_sql_query(
        """
        SELECT SUM(prestamos) AS feb_1_10
        FROM prestamos
        WHERE fecha BETWEEN '2026-02-01' AND '2026-02-10'
        """,
        conexion,
    )
    print(febrero)

    enero_completo = pd.read_sql_query(
        """
        SELECT SUM(prestamos) AS enero
        FROM prestamos
        WHERE fecha BETWEEN '2026-01-01' AND '2026-01-31'
        """,
        conexion,
    )
    print(enero_completo)
finally:
    conexion.close()
```

Guárdalo en `Unidad 10/` y ejecútalo desde esa carpeta. Resultado:

```text
Filas cargadas: 4
   feb_1_10
0        20
   enero
0     30
```

Se lee así:
- `feb_1_10` = 20 coincide con la tarjeta: diferencia 0, **Coincide**.
- `enero` = 30 **no** coincide con el 10 de la tarjeta «mismo tramo de enero». Pero el error está en la consulta, no en el tablero: sumó enero completo (1 al 31) y no del 1 al 10. Con el filtro equivalente, `BETWEEN '2026-01-01' AND '2026-01-10'`, da 10.

## Tu práctica (3 pasos)

| Qué | Dónde | Nombre |
| --- | --- | --- |
| Ventas diarias (preparadas por el docente, **no se modifican**) | `Unidad 10/` | `248_ventas_diarias.csv` |
| Tu tablero, solo de consulta (**no se modifica**) | `Unidad 10/` | `251_resumen.pdf` |
| Tu script de control | `Unidad 10/` | `252_control.py` |
| Tu matriz de control y tus notas | `Unidad 10/` | `252_calidad.md` |

No necesitas abrir Power BI: las cifras del tablero las tomas de tu `251_resumen.pdf`.

**Paso 1. Inventario de cifras.**
En `252_calidad.md`, haz una tabla con estas 9 cifras del PDF y los filtros que producen cada una:
- las 4 tarjetas: `Ventas`, `Ventas mes anterior`, `Variación` y `Variación %`;
- las 4 etiquetas del gráfico de barras: tienda y web, en `Ventas` y en `Ventas mes anterior`;
- un punto del gráfico de líneas: el **día 8**, en `Ventas` y en `Ventas mes anterior`. Como el PDF no tiene etiquetas en la línea, escribe el valor que lees en el eje de forma aproximada.

Columnas: `Cifra | Valor en el tablero | Filtros (mes, días, canal)`.

**Paso 2. Consultas de control.**
1. En `252_control.py`, carga `248_ventas_diarias.csv` en una tabla `ventas` de SQLite en memoria. Imprime cuántas filas se cargaron.
2. Escribe una consulta de control por cada grupo de cifras, con **filtros equivalentes**:
   - el total del 1 al 20 de noviembre y el total del 1 al 20 de octubre;
   - los mismos dos tramos **por canal**, con `GROUP BY`;
   - el día 8 de noviembre y el día 8 de octubre;
   - el número de filas de cada tramo, con `COUNT(*)`.
3. Calcula `Variación` y `Variación %` a partir de los totales, en SQL o en Python. Redondea el porcentaje a 2 decimales.
4. Cierra la conexión con `try` / `finally`, como en el ejemplo.
5. Agrega a tu tabla de `252_calidad.md` tres columnas: `Valor de control | Diferencia | Estado`. El estado es **Coincide** o **No coincide**. Para el día 8, la columna `Valor en el tablero` es aproximada: anota «Coincide» si tu lectura del eje es compatible con el control.

**Paso 3. Un descuadre a propósito.**
1. Agrega al script una consulta que sume **octubre completo**, del 1 al 31, y compárala con la tarjeta `Ventas mes anterior`.
2. En `252_calidad.md`, anota la diferencia y explica en dos frases:
   - ¿El tablero está mal, o la consulta no es equivalente?
   - ¿Qué filtro le falta a la consulta para que lo sea?

**Criterios de comprobación:**
- el script imprime 102 filas cargadas;
- los controles dan: noviembre 5,250 y octubre 5,360; variación −110 y −2.05 %;
- por canal: tienda 3,135 contra 3,125, y web 2,115 contra 2,235;
- día 8: noviembre 185 y octubre 295;
- cada tramo de 20 días tiene 40 filas;
- las 8 cifras exactas tienen diferencia 0, y el día 8 es compatible con lo que se lee en el eje;
- el descuadre de octubre completo es 8,040 contra 5,360, y está explicado como filtro no equivalente;
- `248_ventas_diarias.csv` sigue sin cambios y el script no crea archivos `.db`.

## Preguntas de comprensión (una o dos frases)

1. ¿Por qué la comprobación se hace con SQL fuera de Power BI, y no con otra medida DAX dentro del mismo informe?
2. Si en tu consulta escribes `BETWEEN '2026-11-01' AND '2026-11-2'`, sin el cero, ¿qué crees que pasa con el total? Pruébalo y explica por qué, pensando en que `fecha` es texto.
3. Si una cifra del tablero no coincide con tu control, ¿qué revisas primero, y por qué?

**Lo que repasas:**
- SQLite desde Python, con `try` / `finally` (Unidad 4);
- `pd.read_csv` (Unidad 5);
- `SUM`, `COUNT`, `WHERE`, `BETWEEN` y `GROUP BY` (Unidades 3 y 4);
- tipos de datos, texto contra fecha (233);
- conciliación de dos fuentes (236);
- mismo tramo (248) y variación absoluta y relativa (249).
