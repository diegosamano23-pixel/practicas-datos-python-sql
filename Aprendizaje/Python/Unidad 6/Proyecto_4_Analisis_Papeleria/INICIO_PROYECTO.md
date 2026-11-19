> Referencia histórica de trabajo. Al cierre del 2 de noviembre de 2026, los pasos y ajustes de esta guía quedaron revisados. Para ejecutar y consultar los resultados actuales, ver [README](README.md), [informe final](reporte_final.md) y [comprobaciones](COMPROBACIONES.md).

# Proyecto 4: análisis de ventas de una papelería

## Estado y fuentes

Ejercicio 127 completado: evaluación, variación, pruebas, diseño y comprensión revisados. Comienza el proyecto 4 de la unidad 6. La unidad se cierra después de implementar y revisar este proyecto.

Los requisitos aprobados están en `REQUISITOS.md`. Esta guía organiza la primera entrega; no contiene la solución del programa.

Fuentes nuevas, completamente ficticias, creadas para esta práctica el 31 de octubre de 2026:

| Archivo | Contenido recibido | Cobertura |
| --- | --- | --- |
| datos/ventas_papeleria.csv | 134 capturas y 6 columnas originales | Periodo principal enero-junio de 2026; también contiene filas de control fuera del periodo y problemas de calidad deliberados. |
| datos/catalogo_productos.csv | 10 productos y 3 columnas | Catálogo utilizado para relacionar productos, nombres y categorías. |

La fuente comercial principal del caso abarca los seis meses, sin archivos mensuales adicionales pendientes. Eso no convierte las capturas inválidas o en conflicto en ventas conocidas: esas incidencias limitan lo que puede afirmarse de los resultados aceptados. No representan datos reales ni resultados de una empresa.

Las columnas originales de ventas son `venta_id`, `fecha`, `producto_id`, `cantidad`, `precio_unitario` e `importe`. Las de catálogo son `producto_id`, `nombre_producto` y `categoria`.

Las fuentes incluyen copias, conflictos, datos ausentes o no válidos y referencias que requieren revisión. El catálogo contiene una categoría ausente permitida y distintas formas de escribir categorías. Se conservan deliberadamente para que apliques las reglas del diseño. No editar los CSV para resolver esas incidencias.

El periodo inicial del análisis será `[2026-01-01, 2026-07-01)`. Los importes representan pesos mexicanos; el caso no incluye descuentos, devoluciones, impuestos ni envío.

## Antes de programar: perfilado de datos

Perfilar datos significa revisar su estado inicial: cuántas filas y columnas hay, qué campos existen, cómo se han leído y dónde aparecen ausentes o posibles problemas. Se utiliza antes de decidir qué limpiar, para poder explicar después qué cambió.

Ejemplo distinto del proyecto, ejecutable con pandas:

```python
import pandas as pd

personas = pd.DataFrame({
    "nombre": ["Ana", None],
    "edad": ["21", "error"],
})

print(personas.shape)       # (2, 2)
print(personas.dtypes)
print(personas.isna().sum())
```

La ausencia del nombre se detecta con `isna()`. El texto `error` en edad no es un ausente: requiere una validación numérica posterior. Por eso un perfil inicial no equivale a una limpieza completa.

Al cargar las fuentes del proyecto, utiliza `dtype=str` en `pd.read_csv`. Así conservas los valores de origen como texto para validarlos después en columnas nuevas. Los campos vacíos siguen necesitando revisión como ausentes.

## Primera entrega: carga e inventario inicial

Crear `analisis_papeleria.py` dentro de la carpeta del proyecto y desarrollar lo siguiente:

1. Una función `cargar_datos` que reciba las dos rutas, lea ambos CSV y devuelva sus dos DataFrames. Recuerda recibir por separado los dos resultados al llamarla.
2. En ventas, añadir `fila_origen` antes de filtrar u ordenar: una secuencia desde 1 hasta el número de capturas. La primera fila de datos, después del encabezado, tiene `fila_origen = 1`. Todas las capturas deben conservar un número único.
3. Un bloque principal protegido con `if __name__ == "__main__":` que llame a la función y muestre el perfil inicial de las dos tablas.
4. Mostrar primeras cinco filas, dimensiones, nombres de columnas, tipos leídos y cantidad de ausentes por columna. El número de filas debe coincidir con la tabla de fuentes de esta guía; ventas tendrá una columna adicional por `fila_origen`.
5. Si no se encuentra alguna fuente, presentar un mensaje que permita entender que no se pudo leer un archivo. No confundir ese error con un archivo leído que contiene filas inválidas.

Crear también `inventario_inicial.md` con las fuentes utilizadas, dimensiones, campos, tipos leídos, ausentes y al menos tres observaciones que quieras revisar durante la validación. Las observaciones deben basarse en los datos; todavía no son conclusiones sobre ventas.

En esta entrega no se eliminan filas, no se resuelven duplicados ni se exportan tablas limpias o gráficos. Todas las capturas siguen disponibles para la fase de validación y sus decisiones. No es necesario crear otro entorno virtual.

## Ejecución

Ubicar la terminal en `Proyecto_4_Analisis_Papeleria`. Las rutas que recibe la carga serán `datos/ventas_papeleria.csv` y `datos/catalogo_productos.csv`.

Utilizar el Python del entorno de Unidad 6, que está un nivel arriba de esta carpeta:

```powershell
..\.venv\Scripts\python.exe .\analisis_papeleria.py
```

## Revisión y fases posteriores

Se comprobará que las dos tablas se cargan, que sus campos originales y sus capturas se conservan y que `fila_origen` permite rastrear cada registro. También deberás explicar por qué leer números como texto no significa que ya estén validados.

Después de aprobar esta entrega, se continuará con validación y exclusiones, duplicados y conflictos, unión, métricas y comprobaciones, exportación y gráficos, pruebas e informe. Cada fase se explicará antes de pedir su implementación. El programa, las pruebas y el informe final los desarrollarás durante el proyecto; los archivos de esta carpeta son el material inicial.
