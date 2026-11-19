# Ejercicio 128 Porcentajes tasas y denominadores

Unidad 7, iniciada el 2 de noviembre de 2026. Estado: En proceso. La solución la desarrolla Diego; este archivo contiene explicación y actividad, no la solución completa.

## Qué vamos a medir

El denominador es la cantidad que utilizamos como referencia en una división. En una tasa de conversión, comparamos cuántas personas completaron una acción con cuántas tuvieron la oportunidad de hacerla. Para este ejercicio cada visitante se cuenta una sola vez en su canal y cada comprador es una de esas personas; no se cuentan pedidos ni piezas.

Conversión porcentual = compradores / visitantes × 100.

Por ejemplo, si 12 de 40 visitantes compraron, la conversión es 30%. El denominador es 40, porque estamos preguntando qué parte de los visitantes compró. Dividir entre los 12 compradores respondería otra pregunta.

El crecimiento porcentual compara un valor actual con uno anterior. La referencia es el valor anterior:

Crecimiento porcentual = (actual - anterior) / anterior × 100.

Por ejemplo, pasar de 80 a 100 representa un aumento de 20 y un crecimiento de 25%. Se divide entre 80, no entre 100. El porcentaje no es la cantidad aumentada: conserva la referencia.

Una base igual a 0 no permite calcular estas tasas mediante división. Se devolverá None y se mostrará No calculable. Esto es distinto de una tasa de 0%, que puede existir si hay visitantes y ninguno compra, o de un crecimiento de -100% cuando se pasa de un valor positivo a 0.

## Ejemplo distinto del ejercicio

Ejecutable con Python, sin bibliotecas externas:

```python
compradores = 12
visitantes = 40
porcentaje = compradores / visitantes * 100
print(f"Conversión: {porcentaje:.2f}%")
# Conversión: 30.00%
```

Este ejemplo tiene una base distinta de 0. En la actividad, las funciones deben comprobar la base antes de dividir. Si reciben datos correctos con base 0, se conserva ese dato y se informa que la tasa no se puede calcular; no se inventa una base de 1.

## Actividad

Crear `128_porcentajes_tasas.py` en esta carpeta. Antes de programar, calcular a mano o con calculadora las tasas de los dos canales con visitantes y los cambios con base positiva. Después comprobar que el programa coincide con esos cálculos.

Datos de conversión:

```python
canales = [
    {"canal": "En línea", "visitantes": 200, "compradores": 30},
    {"canal": "Tienda", "visitantes": 80, "compradores": 20},
    {"canal": "Sin actividad", "visitantes": 0, "compradores": 0},
]
```

1. Escribir `calcular_conversion(visitantes, compradores)`. Debe devolver el porcentaje y devolver None si visitantes es 0. Los datos de esta práctica son conteos válidos; no se piden todavía entradas por teclado ni un validador general de datos.
2. Recorrer la lista de diccionarios y mostrar canal, visitantes, compradores y conversión con dos decimales. Si el resultado es None, mostrar No calculable en lugar de aplicarle el formato numérico.
3. Escribir `calcular_crecimiento(anterior, actual)`. Debe devolver el cambio porcentual y devolver None si anterior es 0. Probar 1000 a 1200, 1000 a 800, 1000 a 0 y 0 a 500. El valor actual igual a 0 no debe bloquear el cálculo si la base anterior es positiva.
4. Comparar los canales por número de compradores y por conversión. Explicar si ambos criterios dan el mismo orden, sin afirmar que la diferencia demuestra una causa o cuál canal dará mayor beneficio.

Se refuerzan funciones, return, None, condicionales, listas de diccionarios, for y presentación con f-strings. No es necesario utilizar pandas ni NumPy para este ejercicio.

## Ejecución

Desde la carpeta Unidad 7:

```powershell
py 128_porcentajes_tasas.py
```

Al ser una práctica de Python sin bibliotecas externas, no necesita instalar paquetes. El entorno de esta unidad se preparará cuando lo requieran las herramientas siguientes.

## Preguntas de comprensión

1. ¿Qué representa el denominador de la conversión y por qué se utiliza esa cantidad?
2. ¿El canal con más compradores tiene necesariamente la mayor conversión? Explicarlo con los datos del ejercicio.
3. ¿Por qué el canal sin visitantes muestra No calculable en lugar de 0%? ¿Qué diferencia tiene con un canal que sí recibió visitantes y no tuvo compradores?

La revisión comprobará código, cálculos y explicación antes de continuar al 129. Este ejercicio no se considera completado por crear el archivo.
