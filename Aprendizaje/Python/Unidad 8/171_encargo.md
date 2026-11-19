# Ejercicio 171. Listas, conjuntos y diccionarios

Imagina que un pipeline recibe pedidos de un archivo. A veces necesitas revisar los registros en el orden en que llegaron. Otras veces solo quieres saber si un identificador ya apareció o consultar su cantidad más reciente.

| Estructura | Qué guarda | Cuándo usarla |
| --- | --- | --- |
| Lista | Una secuencia que admite repeticiones | Para recorrer todos los registros en orden |
| Conjunto (`set`) | Valores únicos | Para comprobar si un identificador existe |
| Diccionario (`dict`) | Una asociación de clave a valor | Para recuperar la cantidad de un pedido por su identificador |

Buscar un valor con `in` en una lista puede requerir recorrerla completa. Ese costo crece con el número de elementos y se escribe **O(n)**. Para identificadores como los de la práctica, el conjunto y el diccionario suelen buscar en tiempo promedio **O(1)**. Eso describe cómo crece el trabajo de búsqueda al aumentar los datos. Preparar estas estructuras también requiere recorrer los registros y reservar memoria para los identificadores únicos. [Python, estructuras de datos](https://docs.python.org/3.14/tutorial/datastructures.html), [Python, implementación y costo de búsqueda](https://docs.python.org/3.14/faq/design.html#how-are-dictionaries-implemented-in-cpython).

## Ejemplo con ubicaciones

El ejemplo usa Python básico. No necesitas instalar paquetes.

```python
ubicaciones = [("A1", "pasillo 1"), ("A2", "pasillo 2"), ("A1", "pasillo 3")]

codigos = []
por_codigo = {}

for codigo, pasillo in ubicaciones:
    codigos.append(codigo)
    por_codigo[codigo] = pasillo

unicos = set(codigos)

print(len(codigos), len(unicos))
print("A1" in unicos, "A9" in unicos)
print(por_codigo.get("A1"), por_codigo.get("A9"))
```

Cada vuelta del `for` separa la pareja en código y pasillo. `set(codigos)` guarda cada código una vez. La asignación `por_codigo[codigo] = pasillo` reemplaza el valor si ya existe la clave. `.get()` devuelve el valor o `None` si la clave está ausente. La salida es `3 2`, `True False` y `pasillo 3 None`. [Python, operaciones de diccionario](https://docs.python.org/3.14/library/stdtypes.html#dict.get).

## Tu práctica

1. Crea `171_estructuras_busqueda.py` en Unidad 8. Usa la lista de pares `[("P101", 3), ("P102", 5), ("P101", 4), ("P103", 2)]`. Cada par tiene un identificador y una cantidad. La regla del ejercicio es conservar todos los registros en el historial y usar la última cantidad registrada para consultas por identificador.
2. Construye una lista de identificadores en el orden recibido, un conjunto de identificadores únicos y un diccionario de cantidades por identificador. Imprime la lista en su orden original y muestra cuántos registros e identificadores únicos tienes.
3. Para `P101` y `P104`, muestra si aparecen mediante `in` en la lista y en el conjunto. Usa `.get()` en el diccionario para obtener su cantidad o `None` si el pedido está ausente.

Ejecuta `py 171_estructuras_busqueda.py` desde Unidad 8.

- ¿Qué estructura usarías para guardar el historial y qué valor conserva el diccionario para P101?
- Si necesitas comprobar miles de veces si existe un ID, ¿qué ganas al construir un conjunto y qué costo agregas al hacerlo?
