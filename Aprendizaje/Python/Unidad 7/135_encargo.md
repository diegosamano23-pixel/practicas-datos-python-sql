# Ejercicio 135: media ponderada

Estado: En proceso. El alumno crea 135_media_ponderada.py. Refuerza denominadores, acumuladores, listas de diccionarios, funciones, None y unidades. Sin paquetes nuevos ni edición de ejercicios anteriores.

## Explicación previa

La media simple da igual peso a cada observación. Si cada fila es un producto con precio y cantidad vendida, promediar precios entre filas responde cuál es el precio medio de esos productos, no cuál fue el precio medio de cada unidad vendida.

Ejemplo distinto: producto A a10MXN con1unidad vendida y producto B a20MXN con3unidades. Media simple de precios=(10+20)/2=15MXN/pieza. Importe total=10*1+20*3=70MXN; unidades=4piezas. Media ponderada=70/4=17.50MXN/pieza, equivalente a promediar [10,20,20,20].

El peso o ponderación indica cuánto contribuye cada valor. Aquí el peso de cada precio es la cantidad vendida; no necesita ser un porcentaje. La fórmula general es suma(valor*peso)/suma(pesos).

```python
precios = [10, 20]
cantidades = [1, 3]
media_simple = sum(precios) / len(precios)
importe = 10 * 1 + 20 * 3
unidades = sum(cantidades)
media_ponderada = importe / unidades
print(media_simple)  # 15.0
print(media_ponderada)  # 17.5
```

Las dos medias describen preguntas diferentes. En datos válidos con cantidades no negativas y total positivo, la ponderada debe quedar entre menor y mayor precio con ventas. Si aumenta la cantidad de un producto, su precio tiene más peso sin cambiar los precios unitarios. Cantidad0 no aporta al importe ni al total de unidades. Si todas son0, precio medio por unidad vendida no es calculable; devuelve None. El precio medio de los productos del catálogo sí puede existir.

## Actividad

```python
productos = [
    {"nombre": "Pluma", "cantidad": 10, "precio": 12.50},
    {"nombre": "Cuaderno", "cantidad": 2, "precio": 35.00},
    {"nombre": "Borrador", "cantidad": 8, "precio": 7.00},
]
```

Cada fila es un producto distinto. cantidad significa unidades vendidas en el periodo, no existencias; precio es MXN/pieza, sin descuentos, impuestos ni envío. Los productos se consideran piezas contables para este ejercicio. Las entradas son listas no vacías, precios positivos y cantidades no negativas.

1. Calcula manualmente importe total, unidades totales, media simple de precios y media ponderada antes de programar.
2. Escribe resumir_precios(productos). Devuelve un diccionario con importe_total, unidades_totales, media_simple y media_ponderada. Acumula cantidades, precios y cantidad*precio con for; los acumuladores se inicializan antes. Usa número de productos como denominador de media simple y unidades totales como denominador de ponderada. Si total de unidades es0, media_ponderada debe ser None; el resto del diccionario sigue disponible. No se solicita manejar listas vacías ni entradas arbitrarias.
3. Fuera de la función muestra ambos promedios con dos decimales y MXN/pieza, importe con MXN y cantidades con piezas. Para None muestra No calculable; compruébalo antes del formato decimal. No sustituyas el resultado por cero ni la media simple.
4. Usa también sin_ventas=[{"nombre":"Regla","cantidad":0,"precio":15.00}] y muestra su resumen completo. La media simple describe el precio del producto en catálogo; la ponderada describe precio por unidad efectivamente vendida.
5. Escribe un comentario indicando qué promedio usarías para informar el ingreso por unidad vendida y por qué. No hace falta duplicar las unidades en una lista ni usar np.average.

Desde Unidad7:

```powershell
py 135_media_ponderada.py
```

## Preguntas de comprensión

1. ¿Por qué el denominador de la ponderada es unidades vendidas y no número de productos?
2. Si aumentan las unidades vendidas de Cuaderno sin cambiar precios ni cantidades de los otros productos, ¿cambia la media simple? ¿Hacia qué precio se mueve la ponderada?
3. Si todas las cantidades son0, ¿por qué devolver None para la ponderada y no0?

Pendiente revisión de código y comprensión antes136. No se exige dataset CSV, pandas, gráficos ni unittest extra.
