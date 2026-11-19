# Análisis de ventas de una papelería

## Objetivo

El objetivo del proyecto es analizar las ventas de una papelería para conocer cuáles son los productos con más unidades vendidas, qué categorías generan mayor importe y cómo cambia el importe entre los meses. Para realizar los reportes primero se validan las capturas y se separan las aceptadas de las excluidas.

Los datos son ficticios y se utilizan para practicar. El proyecto corresponde al cierre de la Unidad 6 de preparación y análisis de datos. El programa y los tests se desarrollaron durante el estudio con consultas y revisión asistida; la documentación final se redactó con apoyo de IA a partir del código, la redacción anterior y los resultados comprobados.

## Fuentes y periodo

- `datos/ventas_papeleria.csv`: 134 capturas de líneas de venta y seis columnas originales.
- `datos/catalogo_productos.csv`: 10 productos, con nombre y categoría; un producto tiene categoría ausente.

El reporte incluido analiza desde `2026-01-01` incluido hasta `2026-07-01` excluido. Las fuentes contienen también capturas fuera de ese periodo y datos con problemas de calidad. No deben editarse los CSV originales para hacer que pasen las validaciones.

Cada `venta_id` identifica una línea comercial. Una línea puede tener varias unidades de un producto; no representa un ticket con varios productos. `fila_origen` identifica cada captura recibida.

## Requisitos e instalación

Se comprobó la ejecución con Python 3.14.5, pandas 3.1.0, NumPy 2.5.4 y Matplotlib 3.11.2, en Windows. Las tres bibliotecas utilizadas directamente están registradas en `requirements.txt`; `unittest` y `datetime` forman parte de Python.

Durante el curso se puede seguir utilizando el entorno de Unidad 6. Si se desea preparar un entorno propio para este proyecto, abrir la terminal dentro de esta carpeta y ejecutar:

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

No es necesario activar el entorno si se utiliza directamente su ejecutable. La revisión de carpeta limpia se realizó con el entorno de Unidad 6 ya instalado; no se presenta como una instalación nueva de todas las bibliotecas desde internet.

## Ejecución

Desde `Proyecto_4_Analisis_Papeleria`, utilizando el entorno de Unidad 6:

```powershell
..\.venv\Scripts\python.exe .\analisis_papeleria.py
```

Para reproducir los resultados del informe, ingresar:

```text
Inicio: 2026-01-01
Final: 2026-07-01
```

Si se creó el entorno propio del proyecto, utilizar `.\.venv\Scripts\python.exe` en lugar de `..\.venv\Scripts\python.exe`. Los puntos indican carpetas distintas: `..` sube a Unidad 6 y `.` se refiere a esta carpeta.

La carpeta `salidas` debe existir antes de ejecutar. Si se copió el proyecto sin esa carpeta, crearla:

```powershell
New-Item -ItemType Directory -Path .\salidas -Force
```

El programa solicita dos fechas válidas y comprueba que el inicio sea anterior al final. Genera las salidas y muestra tres ventanas de gráficos; cerrar cada ventana permite continuar a la siguiente. Los resultados se guardan con nombres fijos, por lo que otra ejecución reemplaza los anteriores.

## Reglas principales

1. Se conservan las seis columnas originales y se crean columnas de trabajo para convertir fechas y números.
2. Los identificadores y las cantidades deben ser enteros positivos. Los precios e importes deben ser numéricos y mayores que 0; el precio debe tener hasta dos decimales.
3. `importe_validado` contiene el importe recibido convertido a número. Debe coincidir con cantidad por precio. `importe_calculado` es el cálculo redondeado a dos decimales que utilizan los resúmenes.
4. Las copias exactas conservan una captura. Las capturas con el mismo `venta_id` y datos distintos quedan excluidas por conflicto antes de filtrar el periodo.
5. Los productos desconocidos quedan excluidos. Un catálogo con claves inválidas o repetidas o con nombres ausentes no permite continuar el análisis.
6. La categoría ausente o vacía se muestra como `SIN CATEGORIA` sin eliminar la venta válida ni modificar el original.
7. Se comprueba la conservación de capturas, unidades e importes. Para dinero se usan tolerancias explícitas pequeñas; los conteos y las unidades se comparan exactamente.
8. Las variaciones mensuales utilizan meses ordenados. La primera variación queda ausente y no se asigna un porcentaje si el importe anterior es 0. Un mes que no aparece no demuestra que hubo cero ventas.

## Resultados comprobados

| Comprobación | Resultado enero-junio |
| --- | ---: |
| Capturas recibidas | 134 |
| Capturas aceptadas | 107 |
| Capturas excluidas | 27 |
| Productos distintos vendidos | 10 |
| Unidades vendidas | 684 |
| Importe total MXN | 40,312.20 |

El [informe final](reporte_final.md) contiene los hallazgos, gráficos, recomendaciones y límites. El [registro de comprobaciones](COMPROBACIONES.md) distingue las pruebas automatizadas de las verificaciones adicionales.

## Archivos generados

| Archivo en salidas | Contenido |
| --- | --- |
| ventas_limpias.csv | Capturas aceptadas con originales, conversiones, importe calculado, nombre y categoría. |
| ventas_excluidas.csv | Capturas excluidas con fila_origen y motivo; el texto del motivo indica calidad o alcance. |
| resumen_mensual.csv | Líneas, productos distintos, unidades, importe y variaciones por mes. |
| resumen_productos.csv | Métricas por producto. |
| resumen_categorias.csv | Métricas por categoría y mes. Para el gráfico se suman todos los meses por categoría. |
| unidades_por_producto.png | Barras de unidades vendidas por producto. |
| importe_mensual.png | Línea del importe por mes. |
| importe_por_categoria.png | Barras horizontales del importe por categoría durante todo el periodo. |

`ventas_distintas` cuenta líneas comerciales distintas dentro de cada grupo. Los productos distintos no deben sumarse entre meses para obtener el total del periodo. Los CSV se exportan sin añadir el índice de pandas.

## Pruebas

Desde esta carpeta, utilizando el entorno de Unidad 6:

```powershell
..\.venv\Scripts\python.exe -m unittest -v test_analisis_papeleria.py
```

El archivo contiene tres tests: periodo enero-junio, periodo ampliado y conflicto de importes. El resultado comprobado fue `Ran 3 tests` y `OK`. Como cada prueba llama a la limpieza, puede aparecer el aviso de categoría ausente; es una condición permitida del catálogo.

Las 27 comprobaciones complementarias de revisión no se presentan como 27 métodos adicionales de ese archivo. Sus casos y resultados están en `COMPROBACIONES.md`.

## Documentación y límites

- [Requisitos y diccionario](REQUISITOS.md).
- [Inventario de las fuentes](inventario_inicial.md).
- [Informe final](reporte_final.md).
- [Comprobaciones](COMPROBACIONES.md).

Los datos describen un caso de práctica. No permiten calcular ganancias, demostrar causas ni predecir ventas reales. Para utilizar otras fuentes deben conservarse los encabezados y tipos de entrada esperados; el programa recibe los valores originales como texto. Si faltan meses se debe comprobar su continuidad antes de interpretar las variaciones como cambios de un mes al siguiente. La validación actual está orientada a estos CSV; no es un sistema de producción ni una herramienta para entradas de cualquier formato.
