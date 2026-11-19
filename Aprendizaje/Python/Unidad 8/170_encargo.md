# Ejercicio 170. Objetos sencillos con dataclass

Cuando un paso del pipeline limpia un registro, el paso siguiente necesita saber qué campos encontrará. Si todos los pedidos tienen los mismos campos, puedes declararlos una vez en una clase y crear un objeto por pedido. La **clase** define la estructura y cada **objeto** guarda sus propios valores.

Una `dataclass` es una clase para la que Python genera algunas operaciones a partir de los campos anotados. Por ejemplo, genera `__init__`, que recibe los valores al crear el objeto, y una representación que muestra los campos al imprimirlo. [Python, dataclasses](https://docs.python.org/3.14/library/dataclasses.html).

## Entorno y ejemplo

`dataclasses` viene con Python. No necesitas instalar paquetes. Prueba este ejemplo en `ejemplo_archivo.py` con `py ejemplo_archivo.py`.

```python
from dataclasses import dataclass

@dataclass
class ArchivoEntrada:
    nombre: str
    filas: int
    codificacion: str = "utf-8"

archivo = ArchivoEntrada(nombre="clientes.txt", filas=12)
print(archivo)
print(archivo.filas, archivo.codificacion)
```

`@dataclass` va justo arriba de la clase y aplica las operaciones generadas. `nombre` y `filas` son campos que se deben proporcionar al crear el objeto. `codificacion` tiene un valor por defecto y se usa cuando se omite ese argumento. El punto permite leer un atributo, como en `archivo.filas`. El ejemplo imprime el objeto y luego `12 utf-8`. Los tipos documentan los valores esperados. La validación sigue siendo un paso explícito, como en el 169. [Python, anotaciones de tipos](https://docs.python.org/3.14/library/typing.html).

## Tu práctica

1. Crea `170_registros_dataclass.py` en Unidad 8. Declara una clase `Pedido` con `id_pedido` de tipo `str`, `cantidad` de tipo `int` y `prioritario` de tipo `bool` con valor por defecto `False`.
2. Dentro del bloque `if __name__ == "__main__":`, crea `P101` con cantidad 3 y deja la prioridad por defecto. Crea `P102` con cantidad 5 y prioridad `True`. Imprime ambos objetos y el total de unidades, sumando las cantidades mediante sus atributos.
3. Crea también un diccionario que represente los mismos datos de `P101`. Muestra cómo lees la cantidad del objeto y del diccionario. Explica en el chat cuándo te bastaría el diccionario y cuándo te ayudaría declarar una clase.

Ejecuta `py 170_registros_dataclass.py` desde Unidad 8. Si tienes un entorno virtual activado, puedes usar `python`.

- ¿Qué código genera `@dataclass` para que puedas crear un `Pedido` pasando sus valores?
- ¿Qué valor recibe `prioritario` si lo omites? ¿La anotación `cantidad: int` rechazaría por sí sola `"cinco"`?
