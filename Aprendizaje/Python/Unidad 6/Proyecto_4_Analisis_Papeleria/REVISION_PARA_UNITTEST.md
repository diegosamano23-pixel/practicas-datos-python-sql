> Referencia histórica de trabajo. Al cierre del 2 de noviembre de 2026, los pasos y ajustes de esta guía quedaron revisados. Para ejecutar y consultar los resultados actuales, ver [README](README.md), [informe final](reporte_final.md) y [comprobaciones](COMPROBACIONES.md).

# Revisión para preparar las pruebas del proyecto 4

Revisión del 1 de noviembre de 2026. Las líneas indicadas corresponden a la versión revisada y cambiarán cuando edites el programa. Esta guía no modifica ni resuelve el código del alumno.

## Qué ya está bien

- Compruebas las tres columnas requeridas del catálogo antes de utilizarlas.
- Conservas originales y trabajas sobre copias.
- Las conversiones numéricas y de fechas se guardan en columnas nuevas.
- Compruebas ausentes por separado y exiges identificadores enteros positivos en ventas.
- Precio e importe se comparan con tolerancias explícitas dentro del filtro.
- Los resúmenes suman unidades y cuentan productos distintos.
- El bloque principal comprueba que inicio sea anterior a fin.
- La columna numérica del catálogo ya se utiliza como Serie, sin intentar seleccionar una columna dentro de ella.

No necesitas rehacer estos puntos. El programa actual se detiene porque rechaza una categoría ausente que el diseño permite.

## 1. Permitir categoría ausente y separar el aviso del cálculo

Referencias: bloque de catálogo, aproximadamente líneas 103–113.

- Retirar los errores que rechazan el catálogo por una categoría ausente. La columna `categoria` debe existir, pero sus valores pueden faltar.
- Conservar la categoría original y utilizar `SIN CATEGORIA` en la columna derivada. Considerar también el texto vacío después de quitar espacios como ausencia de información.
- Para mostrar un aviso, comparar primero cada valor con la etiqueta y después reducir la máscara con `.any()`. `columna.any() == 'SIN CATEGORIA'` compara un booleano con un texto y no hace esa búsqueda.
- Dejar un solo cálculo del importe y una sola unión después de las validaciones. Mostrar un aviso de categoría no debe seleccionar otra versión del cálculo.
- Ese cálculo debe redondear el importe de cada línea a dos decimales.

Comprobación: un producto conocido con categoría ausente y una venta válida debe conservar la venta y su importe. Con las fuentes completas del proyecto y el periodo enero-junio, la función debe poder terminar con 107 aceptadas y 27 excluidas.

## 2. Completar los valores obligatorios del catálogo

Referencias: aproximadamente líneas 91–102.

- Mantener las comprobaciones que ya funcionan: clave no repetida, convertible a número, no ausente y positiva; nombre no vacío después de quitar espacios.
- Añadir que la clave numérica sea entera. Un valor positivo como 101.5 tampoco cumple el diseño.
- Añadir la comprobación de nombre ausente. `str.strip().eq('')` detecta texto vacío, pero no sustituye a `isna()`.
- Comprobar la unicidad de acuerdo con el identificador numérico validado, conservando el texto original para trazabilidad.
- Cuando un campo obligatorio sea inválido, detener el análisis con `ValueError` y un mensaje que explique la causa.

Comprobación: un catálogo con un nombre ausente, una clave fraccionaria o una clave repetida debe producir un error claro. La categoría ausente no pertenece a ese grupo de errores.

## 3. Detectar conflictos antes de perder capturas por el filtro

Referencias: selección de aceptadas en líneas 44–45 y duplicados en 47–57.

Ahora buscas contradicciones solo en `ventas_acep`; para entonces una de las capturas puede haber quedado fuera por su fecha, cantidad o importe. Así deja de verse el conflicto de identidad.

Orden de trabajo propuesto, sin escribir la función completa:

1. Examinar todas las capturas con identificador de línea válido, antes de descartarlas por periodo o por otros campos.
2. Distinguir copias exactas de versiones con datos de negocio diferentes. Comparar fecha, producto, cantidad, precio e importe recibido. El importe recibido o su conversión numérica no equivale al importe recalculado.
3. Guardar los identificadores que tienen versiones en conflicto y excluir sus capturas hasta revisar evidencia, según la regla del diseño.
4. Incorporar esa decisión a la selección de aceptadas. Cada captura debe terminar una sola vez en aceptadas o excluidas; evitar volver a concatenar una captura ya excluida.
5. Para las copias exactas sin conflicto, conservar la de menor `fila_origen` y registrar las otras como duplicadas.

En tus listas actuales repites `fecha_validada` y falta el importe recibido. Usar la misma definición de campos de negocio al identificar y al retirar copias.

Ejemplo: mismo `venta_id = 900`, mismo producto y mismo importe, pero una captura con fecha de junio y otra con fecha de julio. Filtrar primero a enero-junio no permite decidir que junio es la fecha verdadera. Ambas capturas quedan pendientes por conflicto.

Comprobación: con esas dos capturas deben obtenerse 0 aceptadas y 2 excluidas por conflicto, conservando ambas filas originales. Repetir con dos capturas del mismo identificador que tengan importes distintos.

## 4. Terminar las comprobaciones monetarias del bloque principal

Referencias: aproximadamente líneas 172–184.

- Los filtros ya utilizan `rtol=0, atol=1e-8`. Escribir también esos parámetros en las comparaciones monetarias de los resúmenes, que todavía utilizan los valores predeterminados.
- Comprobar explícitamente que el importe numérico recibido sea positivo, además de no ausente y coherente con el cálculo.
- Comparar el mismo importe de trabajo entre detalle y resúmenes. Si estos agrupan `importe_calculado`, utilizar esa columna del detalle para la conciliación global y mensual.
- Comparar cantidades enteras e identificadores exactamente, sin tolerancia monetaria.
- Mantener el mismo periodo a cada lado de las comprobaciones y no sumar conteos de productos distintos de meses diferentes como si fueran aditivos.

Comprobación: una pequeña diferencia de representación decimal puede pasar; una diferencia real de un centavo debe fallar. El caso de importe original inválido o incoherente debe seguir excluido.

## Empezar unittest sin otra vuelta de revisión manual

Puedes crear `test_analisis_papeleria.py` mientras corriges estos cuatro bloques. Las pruebas también sirven para demostrar que cada arreglo funciona; no necesitan esperar a que el programa esté perfecto.

Empezar con una tabla de ventas pequeña y un catálogo pequeño creados en memoria. Primera prueba sugerida: una venta válida cuyo producto tiene categoría ausente. Comprobar que queda aceptada, conserva su importe, obtiene la etiqueta derivada y no modifica las tablas recibidas.

Después cubrir estos casos:

| Caso | Resultado esperado |
| --- | --- |
| Fuente completa, enero-junio | 107 aceptadas y 27 excluidas; mismas capturas originales, sin pérdidas ni repeticiones. |
| Categoría ausente | Venta válida conservada y etiqueta derivada, sin inventar categoría real. |
| Nombre ausente o clave inválida del catálogo | `ValueError` con causa clara. |
| Copia exacta de una línea | Una aceptada y la otra excluida como duplicada. |
| Misma línea con datos en conflicto | Ninguna aceptada; todas sus capturas conservadas entre las excluidas. |
| Cantidad, precio o importe inválidos | Captura excluida con motivo verificable. |
| Límites del periodo | Inicio incluido y fin excluido, sin cambiar las reglas de calidad. |
| Sin líneas aceptadas | Totales y conteos cero, columnas esperadas conservadas. |
| Resúmenes | Unidades e importes coinciden con el detalle para el mismo periodo. |

Para las excepciones, `assertRaises` permite comprobar que la función produzca el tipo de error esperado. Para cifras utiliza aserciones con resultados calculados previamente, no una comparación del resultado consigo mismo. Antes y después de las funciones compara las fuentes con sus copias.

Desde la carpeta del proyecto:

```powershell
..\.venv\Scripts\python.exe -m unittest -v test_analisis_papeleria.py
```

Todavía faltarán los gráficos y entregables finales para completar el proyecto; esta revisión corresponde a la lógica y sus pruebas.
