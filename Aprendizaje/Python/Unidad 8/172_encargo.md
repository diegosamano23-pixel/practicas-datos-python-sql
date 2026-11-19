# Ejercicio 172. Iteradores y generadores

Un pipeline puede leer un archivo grande y trabajar con un registro a la vez. Un **iterador** entrega el siguiente elemento cuando se lo pides y conserva su posición. Un **generador** es un iterador que puedes escribir con una función que usa `yield`. Al llamar a esa función obtienes el generador. Su cuerpo empieza a ejecutarse cuando solicitas un elemento. Cada `yield` entrega un valor y pausa la función hasta la siguiente solicitud. [Python, iteradores y generadores](https://docs.python.org/3.14/tutorial/classes.html#generators).

## Ejemplo

Puedes ejecutar este ejemplo con Python básico. Guarda el bloque en un archivo y ejecútalo con `py nombre_del_archivo.py`.

```python
def codigos_mayusculas(codigos):
    for codigo in codigos:
        yield codigo.upper()

flujo = codigos_mayusculas(["azul", "verde", "rojo"])
print(next(flujo))

for codigo in flujo:
    print(codigo)

print(next(flujo, None))
```

`next(flujo)` obtiene `AZUL`. El `for` continúa con `VERDE` y `ROJO` porque reutiliza el mismo generador. Al agotarse, `next(flujo, None)` devuelve `None`, el valor por defecto que elegimos. Una nueva llamada a `codigos_mayusculas(...)` crea otro generador desde el inicio. [Python, next](https://docs.python.org/3.14/library/functions.html#next).

## Tu práctica

1. En Unidad 8 crea `172_generador_pedidos.py` y `172_pedidos.txt` en la misma carpeta. Guarda estas cuatro líneas en el archivo de texto. La segunda está vacía y la tercera tiene espacios iniciales.

   ```text
   P101

     P102
   P103
   ```

2. Escribe `iterar_pedidos(ruta)`. Abre el archivo en modo lectura con UTF-8 y usa un `for` sobre el archivo abierto para recibir una línea a la vez. Aplica `.strip()` para quitar espacios y saltos de línea de los extremos. Entrega cada ID no vacío con `yield`. Mantén el recorrido dentro de `with` para cerrar el archivo al terminar.
3. En el bloque principal, reutiliza `Path(__file__).resolve().parent` del 168 y únelo con el nombre del archivo mediante `/`. Crea un generador. Obtén y muestra el primer ID con `next(flujo, None)`. Recorre el mismo generador con un `for` para imprimir los restantes y comprueba el agotamiento con otra llamada a `next(flujo, None)`. Procesa las líneas conforme llegan, sin acumularlas en una lista.

Ejecuta `py 172_generador_pedidos.py` desde Unidad 8. La salida debe mostrar P101, P102 y P103 una vez cada uno, seguidos de None. [Python, lectura de archivos por líneas](https://docs.python.org/3.14/tutorial/inputoutput.html#methods-of-file-objects).

- ¿Por qué el `for` empieza en P102 después de obtener P101 con `next`?
- ¿Qué ventaja tiene leer y entregar una línea a la vez si el archivo crece?
