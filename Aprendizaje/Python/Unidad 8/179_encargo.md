# Ejercicio 179. Paginación de una API

Una API puede dividir los resultados en **páginas**. En el contrato de esta API simulada, `items` contiene los registros de la página y `next` contiene la ruta para pedir la siguiente. Cuando `next` vale `None`, terminó el recorrido. Una página vacía puede traer una ruta siguiente.

Para practicar el recorrido sin depender de internet, un diccionario representa las respuestas que devolvería el servidor. Cada llave es una ruta y cada valor es el contenido de la respuesta.

## Ejemplo

Guarda este ejemplo como `ejemplo_paginacion_179.py` en Unidad 8. Usa Python básico, sin imports ni paquetes adicionales.

```python
paginas_colores = {
    "/colores?pagina=1": {"items": ["azul"], "next": "/colores?pagina=2"},
    "/colores?pagina=2": {"items": ["verde"], "next": None},
}

pagina = paginas_colores["/colores?pagina=1"]
print(pagina["items"])

siguiente = pagina["next"]
if siguiente is not None:
    pagina = paginas_colores[siguiente]
    print(pagina["items"])
    print(pagina["next"])
```

Primero se pide la página 1. Luego se usa su `next` como llave para obtener la página 2. Al ejecutar el ejemplo debe mostrar `['azul']`, `['verde']` y `None`.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_paginacion_179.py
```

## Tu práctica

1. Crea `179_paginacion.py` en Unidad 8. Copia estas respuestas simuladas.

```python
paginas = {
    "/pedidos?pagina=1": {
        "items": [{"id": 101}, {"id": 102}],
        "next": "/pedidos?pagina=2",
    },
    "/pedidos?pagina=2": {
        "items": [{"id": 102}, {"id": 103}],
        "next": "/pedidos?pagina=3",
    },
    "/pedidos?pagina=3": {"items": [], "next": "/pedidos?pagina=4"},
    "/pedidos?pagina=4": {"items": [{"id": 104}], "next": None},
}
```

2. Escribe `obtener_pagina(ruta)`. Recibe una ruta y devuelve su respuesta en `paginas`. Después escribe `recorrer_pedidos(ruta_inicial)`. Recibe la primera ruta y devuelve una lista con los IDs únicos, en el orden en que aparecieron por primera vez.
3. En `recorrer_pedidos`, usa un `while` que continúe mientras la ruta actual sea distinta de `None`. En cada vuelta, pide la página, recorre sus `items` y luego actualiza la ruta con `next`. Reutiliza un conjunto `vistos = set()` y `in` del 171 para evitar duplicados. Agrega cada ID nuevo a la lista y al conjunto. Usa la lista para conservar el orden.
4. Empieza por `"/pedidos?pagina=1"` y muestra el resultado. Debes obtener `[101, 102, 103, 104]`. Comprueba también que al empezar por la página 3 obtienes `[104]`. Si llamas dos veces a la función con la misma ruta inicial, debes obtener el mismo resultado.

```powershell
& "..\.venv\Scripts\python.exe" .\179_paginacion.py
```

## Preguntas de comprensión

1. ¿Qué pedido se pierde si detienes el recorrido cuando `items` está vacío? ¿Qué campo determina cuándo terminar?
2. ¿Por qué conviene usar una lista para devolver los resultados y un conjunto para comprobar si cada ID ya apareció?
