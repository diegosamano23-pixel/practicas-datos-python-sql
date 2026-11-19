# Ejercicio 182. JSON anidado

En el 181 leíste el JSON de una API. Aquí cada pedido contiene su propia lista de detalles. Un JSON está **anidado** cuando contiene objetos o listas dentro de otros objetos o listas. **Aplanar** los datos consiste en crear una fila por detalle y copiar los campos del pedido y del origen que ayudan a identificarlo. Conservar ese origen permite rastrear de dónde salió cada fila.

## Ejemplo

Guarda el ejemplo como `ejemplo_anidado_182.py` en Unidad 8. Usa Python básico, sin paquetes adicionales.

```python
datos = {
    "origen": "inventario",
    "sucursales": [
        {"sucursal_id": "NORTE", "productos": [{"codigo": "A1"}, {"codigo": "B2"}]},
        {"sucursal_id": "SUR", "productos": [{"codigo": "C3"}]},
    ],
}

filas = []
for sucursal in datos["sucursales"]:
    for producto in sucursal["productos"]:
        filas.append({
            "origen": datos["origen"],
            "sucursal_id": sucursal["sucursal_id"],
            "codigo": producto["codigo"],
        })

for fila in filas:
    print(fila)
```

El primer `for` selecciona una sucursal. El segundo recorre sus productos. Cada vez que agregas una fila con `append()`, tomas el origen del documento, el ID de la sucursal actual y el código del producto actual. El ejemplo produce tres filas en este orden: NORTE/A1, NORTE/B2 y SUR/C3.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_anidado_182.py
```

## Tu práctica

1. Guarda estos datos como `182_pedidos.json` en Unidad 8.

```json
{
  "origen": "api_pedidos",
  "pedidos": [
    {
      "pedido_id": "P101",
      "canal": "web",
      "detalles": [
        {"producto_id": "A1", "cantidad": 2},
        {"producto_id": "B2", "cantidad": 1}
      ]
    },
    {
      "pedido_id": "P102",
      "detalles": [{"producto_id": "C3", "cantidad": 4}]
    },
    {
      "pedido_id": "P103",
      "detalles": []
    }
  ]
}
```

2. Crea `182_json_anidado.py` y escribe `aplanar_pedidos(datos)`. La función recibe el diccionario que produce `json.load()` y devuelve una lista de diccionarios. Genera una fila por detalle y conserva el orden de los pedidos y sus detalles. Incluye `origen`, `pedido_id`, `canal`, `producto_id` y `cantidad` en cada fila.
3. `canal` es opcional. Si falta, usa `pedido.get("canal", "sin_canal")`. Los demás campos que lees son obligatorios. Si falta uno, lanza un `ValueError` que nombre la clave. Puedes comprobar su presencia con `if "cantidad" not in detalle:` antes de acceder a ella. Una lista `detalles` presente y vacía produce cero filas para ese pedido.
4. Carga el archivo con `json.load()` y muestra las filas. Usa `Path(__file__).resolve().parent` para ubicar el JSON junto al script y abre el archivo con `encoding="utf-8"`. `json` y `pathlib` vienen con Python.
5. En una copia de los datos o en un diccionario escrito en Python, quita la clave `cantidad` de un detalle. Comprueba que `aplanar_pedidos()` lanza `ValueError` y que el mensaje menciona `cantidad`.

| origen | pedido_id | canal | producto_id | cantidad |
| --- | --- | --- | --- | --- |
| api_pedidos | P101 | web | A1 | 2 |
| api_pedidos | P101 | web | B2 | 1 |
| api_pedidos | P102 | sin_canal | C3 | 4 |

```powershell
& "..\.venv\Scripts\python.exe" .\182_json_anidado.py
```

## Preguntas de comprensión

1. ¿Por qué aparece `P101` dos veces y qué perderías si quitaras las filas repetidas por `pedido_id`?
2. ¿Por qué usamos un valor por defecto cuando falta `canal` y un error cuando falta `cantidad`?
