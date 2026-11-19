# Ejercicio 129: álgebra y unidades

Estado: En proceso. Antes de escribir el código, calcula cada caso a mano o con calculadora. No requiere paquetes externos. Se refuerzan funciones, return, None, listas, tuplas, for y formato de resultados.

## Explicación previa

Despejar significa dejar sola la cantidad que queremos conocer, conservando la igualdad. En esta práctica no hay descuentos, impuestos ni envío:

importe = cantidad × precio

Dividimos ambos lados entre cantidad para obtener precio = importe / cantidad, si cantidad no es cero. Dividimos ambos lados entre precio para obtener cantidad = importe / precio, si precio no es cero. El signo = en estas ecuaciones expresa igualdad; en Python = asigna y == compara.

Las unidades permiten comprobar la fórmula:
- piezas × MXN/pieza = MXN.
- MXN / piezas = MXN/pieza.
- MXN / (MXN/pieza) = piezas.

Esto se llama análisis dimensional: revisar que el resultado tenga la unidad que corresponde. En equipos de datos ayuda a detectar fórmulas invertidas y cifras con unidades incompatibles.

Ejemplo distinto de los casos de la actividad:

```python
cantidad = 6
importe = 108
precio = importe / cantidad
print(f"Precio: {precio:.2f} MXN/pieza")
```

El precio es 18 MXN/pieza. Al sustituirlo, 6 × 18 devuelve 108 MXN: así se comprueba el despeje.

Si cantidad e importe son 0, no se puede deducir un precio único: 0 × 10 y 0 × 50 producen ambos 0. Devuelve None para la división con denominador cero. No fuerces un resultado de cero ni cambies la base a uno.

## Actividad

Crea 129_algebra_unidades.py. Los datos proporcionados son números no negativos; no se requiere menú ni input ni validación de entradas de texto.

1. Escribe calcular_precio(importe, cantidad). Devuelve el precio o None si cantidad es cero. Recorre una lista de estas parejas (importe, cantidad): (125, 10), (70, 2), (0, 0). Muestra datos de entrada, resultado y unidades. Si devuelve None, muestra No calculable.
2. Escribe calcular_cantidad(importe, precio). Devuelve la cantidad o None si precio es cero. Recorre estas parejas (importe, precio): (140, 35), (31.25, 12.50), (0, 0). Muestra los datos, resultado y unidades.
3. Para cada resultado calculable, sustituye en cantidad × precio y muestra el importe reconstruido. No hace falta agregar pruebas automáticas ni comparaciones exactas de float en este ejercicio.
4. Los productos de estos casos se venden por pieza entera. Si un cálculo devuelve cantidad fraccionaria, consérvala y muestra un aviso para revisar los datos; no la conviertas con int() ni la redondees para aceptarla. Puedes comprobar si un resultado float es entero con resultado.is_integer(): por ejemplo, (7.0).is_integer() devuelve True y (7.5).is_integer() devuelve False. El método comprueba, no modifica el valor. Mostrar dos decimales tampoco cambia el valor calculado.

No se requiere rechazar cantidades fraccionarias de todos los productos del mundo: por kg o metros pueden ser válidas. La regla de piezas enteras pertenece a estos casos.

Desde la carpeta Unidad 7 ejecuta:

```powershell
py 129_algebra_unidades.py
```

## Preguntas de comprensión

1. ¿Por qué divides importe entre cantidad para recuperar el precio?
2. ¿Qué unidad debe tener importe / precio?
3. Si obtienes una cantidad de 2.5 piezas, ¿por qué usar int() no resuelve la inconsistencia?

La explicación y la creación del encargo no acreditan que el ejercicio esté completado.
