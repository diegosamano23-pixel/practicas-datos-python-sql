# Ruta hacia el proyecto 2 · Analizador de ventas

## Objetivo

Preparar y construir un programa de Python que lea ventas de un archivo CSV, detecte registros inválidos, calcule un resumen y guarde un reporte. Es el segundo de cinco proyectos previstos para el portafolio.

El avance se medirá por resultados comprobados, no por horas. Antes de cada ejercicio se presentará un ejemplo resuelto y explicado sobre un caso diferente. Diego escribirá su solución, compartirá el código y las salidas, recibirá pistas y corregirá los errores antes de avanzar.

## Cinco ejercicios preparatorios

| Ejercicio | Concepto nuevo | Entrega propia | Criterio para avanzar |
| --- | --- | --- | --- |
| 9. Registros en memoria | Lista de diccionarios y `for` | Recorrer tres ventas y calcular sus importes | Explicar cómo se accede a cada campo y comprobar el total con datos conocidos. |
| 10. Separar cálculos | Funciones, parámetros y `return` | Función que reciba cantidad y precio y devuelva el importe | Probar al menos dos casos y explicar qué calcula la función y qué hace el programa principal. |
| 11. Leer CSV | `csv.DictReader` y encabezados | Leer un archivo de ventas y mostrar sus campos | Contar las filas y mostrar dos registros sin perder datos. |
| 12. Validar filas | Conversión de tipos y `try`/`except` por registro | Separar ventas válidas e inválidas | Una fila defectuosa no detiene el análisis; explicar por qué se rechazó. |
| 13. Agrupar y reportar | Acumulación por categoría y escritura de texto | Resumen de importes por categoría | Contrastar cifras esperadas y observadas y guardar un reporte legible. |

Cada ejercicio tendrá un enunciado concreto, un ejemplo previo, datos de prueba y una pregunta de comprensión. No se entregará la solución completa al inicio.

## Proyecto 2: analizador de ventas CSV

**Entrada:** un archivo CSV con columnas `producto`, `categoria`, `cantidad` y `precio_unitario`. Usaremos datos ficticios.

**Resultado mínimo:** mostrar cuántas filas son válidas e inválidas, calcular el importe total de ventas y el total por categoría, y guardar un reporte de texto. El programa debe continuar si encuentra una fila inválida y explicar cuál rechazó.

**Entrega para portafolio:** programa, CSV de ejemplo sin datos personales, `README.md` con instrucciones de uso y resultados esperados, y evidencia de pruebas. Se revisará el archivo guardado y se ejecutarán casos normales y con errores antes de marcar el proyecto como completado.

## Orden de trabajo

1. Terminar los ejercicios 9 a 13, uno por uno.
2. Definir el formato y los casos de prueba del proyecto.
3. Construir la primera versión funcional por entregas pequeñas.
4. Probar, corregir y documentar el resultado.

**Siguiente paso inmediato:** comenzar el ejercicio 9 con una explicación guiada de lista de diccionarios. No se necesita preparar el proyecto completo todavía.
