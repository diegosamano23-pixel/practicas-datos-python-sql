# Ejercicio 153. Tamaño muestral y precisión

El ancho de un intervalo es la diferencia entre sus límites. Para una media con desviación poblacional conocida y confianza del 95 %, el ancho es dos veces el margen de error. Por ejemplo, un intervalo de 96 a 104 g tiene un ancho de 8 g y un margen de 4 g. Si el mismo método produce un intervalo de 98 a 102 g, la estimación tiene mayor precisión. [NIST, intervalos de confianza](https://itl.nist.gov/div898/handbook/prc/section1/prc14.htm).

Crea `153_tamano_muestral_precision.py`. Supón una población normal en cada escenario y usa la misma media muestral de 42 minutos para aislar el efecto del tamaño y la dispersión. Mantén el nivel de confianza en 95 %.

| Escenario | Tamaño muestral | Desviación poblacional (minutos) |
| --- | ---: | ---: |
| A | 16 | 8 |
| B | 64 | 8 |
| C | 64 | 16 |

1. Guarda los escenarios en una lista de diccionarios y recórrela con un `for`.
2. Escribe una función que reciba la media muestral, la desviación poblacional y el tamaño. Calcula el error estándar, el margen y los límites como en el ejercicio 152. Obtén el ancho restando el límite inferior al superior.
3. Muestra el nombre de cada escenario, el error estándar, el intervalo y su ancho en minutos. Usa dos decimales al imprimir.

Ejecuta `py 153_tamano_muestral_precision.py` desde Unidad 7.

- Al comparar A con B, ¿qué le pasa al ancho cuando el tamaño se multiplica por cuatro? ¿Por qué?
- Al comparar A con C, ¿cuál intervalo tiene mayor precisión según su ancho? Explica qué pasa al cambiar al mismo tiempo el tamaño y la desviación poblacional.
