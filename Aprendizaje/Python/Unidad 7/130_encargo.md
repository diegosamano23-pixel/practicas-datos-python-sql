# Ejercicio 130: potencias y logaritmos

Estado: En proceso. Refuerza tasas decimales, funciones, None, listas, recorridos y comprobación previa de entradas. No requiere instalación de paquetes. No se entrega solución del alumno.

## Explicación previa

Una potencia con exponente entero positivo repite una multiplicación. 3 ** 4 en Python es 3 × 3 × 3 × 3 = 81. ** es potencia; ^ no lo es. Para una base distinta de cero, exponente cero produce 1.

Crecimiento compuesto significa aplicar la tasa al valor actualizado en cada periodo:

valor_final = inicial × (1 + tasa) ** periodos

Ejemplo distinto: 400 MXN al 5% por periodo durante dos periodos: primero 400 × 1.05 = 420; después 420 × 1.05 = 441. El segundo aumento no se calcula sobre los 400 originales. En Python: 400 * (1.05 ** 2). La tasa se expresa como 0.05, los periodos tienen la misma duración y el factor no tiene unidad. El resultado conserva MXN. Es un escenario con tasa constante supuesta, no evidencia de ventas futuras.

Un logaritmo hace la pregunta inversa a una potencia: ¿a qué exponente hay que elevar una base para obtener este número? log10(1000) = 3 porque 10 ** 3 = 1000.

```python
import math
print(math.log10(1000))  # 3.0
```

math es biblioteca estándar de Python. El logaritmo puede ser fraccionario: el de 25 está entre 1 y 2, porque 25 está entre 10 y 100.

Dominio significa entradas para las que la operación está definida. Para logaritmos reales, el valor debe ser mayor que cero. Antes de llamar math.log10, comprueba la condición. Si no la cumple, devuelve None; no cambies cero por uno ni elimines el signo para forzar el cálculo.

En escala logarítmica, aumentar una unidad en log10 significa multiplicar por 10 el valor original, no sumarle 1. Por eso permite comparar magnitudes de órdenes distintos. El apartado de logaritmos de esta actividad usa números sin unidad; para dinero se interpretaría una razón respecto de una referencia fija, como 1 MXN.

## Actividad

Crea 130_potencias_logaritmos.py dentro de Unidad 7.

1. Antes de programar, calcula manualmente cuánto queda de 1000 MXN al aumentar 10% por periodo, para 0, 1, 2 y 3 periodos. Conserva resultados para compararlos con la salida.
2. Escribe calcular_crecimiento_compuesto(inicial, tasa, periodos). Devuelve el valor final mediante la fórmula explicada. Llámala desde un recorrido de los periodos [0, 1, 2, 3], con inicial 1000 y tasa 0.10. Muestra periodo y valor en MXN con dos decimales. Las entradas dadas son válidas; no necesitas input ni un menú ni controles sobre casos no solicitados.
3. Escribe calcular_log10(valor). Devuelve None si valor es cero o negativo; de lo contrario, devuelve math.log10(valor). Recorre [1, 10, 10000, 0, -10] y muestra entrada y resultado con tres decimales o No calculable. Comprueba None antes de aplicar formato numérico.
4. Para cada logaritmo calculable, muestra 10 ** resultado como reconstrucción del valor original. La presentación con decimales no debe reemplazar el resultado interno. No se pide comparar float con == ni escribir unittest adicionales.

Ejecuta desde Unidad 7:

```powershell
py 130_potencias_logaritmos.py
```

## Preguntas de comprensión

1. ¿Por qué un aumento del 10% usa el factor 1.10 y no 0.10?
2. ¿Por qué compruebas que valor sea mayor que cero antes de llamar math.log10?
3. Si el logaritmo en base 10 aumenta una unidad, ¿el valor original aumenta en uno o se multiplica por diez?

No afirmar que esta simulación asegura crecimiento real. Se revisarán código, resultados y respuestas antes de pasar al ejercicio 131.
