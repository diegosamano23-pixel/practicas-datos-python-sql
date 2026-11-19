# Ejercicio 152. Intervalos de confianza

Un intervalo de confianza para la media poblacional se calcula a partir de una muestra. Si repetimos el muestreo y el cálculo con el mismo método, un procedimiento de confianza del 95 % produce intervalos que contienen la media poblacional alrededor del 95 % de las veces. La media poblacional es fija y los límites cambian entre muestras.

Para una población normal con desviación poblacional conocida, el intervalo del 95 % se construye como media de la muestra ± 1.96 × error estándar. Por ejemplo, si el promedio de una muestra de pesos es de 502 g y el error estándar es de 2 g, el margen de error es de 3.92 g y el intervalo va de 498.08 a 505.92 g. [NIST, intervalos de confianza](https://itl.nist.gov/div898/handbook/prc/section1/prc14.htm).

1. Crea `152_intervalos_confianza.py` en Unidad 7. Con semilla 123, simula 4000 muestras independientes de 16 tiempos cada una. Usa una distribución normal con media poblacional de 40 minutos y desviación poblacional de 8 minutos.
2. Calcula la media de cada fila y el error estándar teórico, usando la desviación poblacional dividida por la raíz del tamaño de cada muestra. Multiplica el error estándar por 1.96 para obtener el margen. Resta y suma ese margen a cada media para construir los límites.
3. Muestra los límites del primer intervalo, en minutos. Con una máscara, cuenta cuántos de los 4000 intervalos contienen 40, incluyendo los extremos. Muestra el conteo y el porcentaje observado. Conserva la precisión de los límites al aplicar la máscara.

Ejecuta `py 152_intervalos_confianza.py` desde Unidad 7.

- ¿Qué cambia entre muestras, la media poblacional o los límites del intervalo? ¿Por qué?
- ¿Qué significa el 95 % y por qué el porcentaje observado puede diferir?
