# Ejercicio 192. Marca de avance y datos tardíos

En este ejercicio la **marca de avance** o *watermark* es la fecha de pedido más reciente que se guardó con éxito. Un pedido puede llegar después aunque su fecha sea anterior a esa marca. La **ventana de reproceso** vuelve a incluir fechas recientes para detectar esos pedidos tardíos. Usaremos una fecha de inicio inclusiva y no fijaremos un límite superior en el lote de práctica. [Microsoft, marcas de avance en cargas incrementales](https://learn.microsoft.com/en-us/azure/data-factory/tutorial-incremental-copy-overview).

## Ejemplo

Guarda el ejemplo como `ejemplo_marca_192.py` en Unidad 8 y ejecútalo desde PowerShell. `datetime` viene con Python.

```python
from datetime import date, timedelta

marca = date.fromisoformat("2026-11-06")
inicio = marca - timedelta(days=2)

fecha_envio = date.fromisoformat("2026-11-04")
print(inicio)
print(fecha_envio >= inicio)
```

`date.fromisoformat()` recibe un texto como `"2026-11-06"` y devuelve una fecha. `timedelta(days=2)` representa dos días. La resta calcula el inicio de la ventana. El ejemplo imprime `2026-11-04` y luego `True` porque la comparación incluye el día inicial. [Python, datetime](https://docs.python.org/3.14/library/datetime.html#date-objects).

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_marca_192.py
```

## Tu práctica

1. Crea `192_marca_avance.py` en Unidad 8. Arriba importa `date` y `timedelta` desde `datetime`. Define `calcular_inicio(marca_texto, dias)`. Recibe la marca como texto y los días como entero. Convierte la marca con `date.fromisoformat()`, réstale `timedelta(days=dias)` y devuelve una fecha. En el bloque principal llama a la función con `"2026-11-15"` y `2`. Imprime el resultado y comprueba que sea `2026-11-13`.
2. Debajo de la primera función y antes del bloque principal, define `seleccionar_pedidos(pedidos, inicio)`. Recibe una lista de diccionarios y la fecha que devolvió el paso 1. Crea una lista vacía, recorre los pedidos y convierte cada `pedido["fecha"]` a `date`. Agrega el diccionario a la lista si la fecha es mayor o igual a `inicio`. Devuelve la lista después del `for`. Conserva el orden de entrada.
3. En el bloque principal, coloca los datos después de calcular el inicio. Llama a `seleccionar_pedidos(pedidos, inicio)`. Imprime los IDs de los pedidos seleccionados. Debes obtener `['P202', 'P203', 'P204']`.

```python
pedidos = [
    {"pedido_id": "P201", "fecha": "2026-11-12"},
    {"pedido_id": "P202", "fecha": "2026-11-13"},
    {"pedido_id": "P203", "fecha": "2026-11-15"},
    {"pedido_id": "P204", "fecha": "2026-11-17"},
]
```

Supón que `P202` acaba de llegar y que `P203` ya se guardó en la carga anterior. Aquí solo seleccionas qué volver a revisar. Para una carga real, la clave del 191 permite actualizar las filas que ya existen.

```powershell
& "..\.venv\Scripts\python.exe" .\192_marca_avance.py
```

## Preguntas de comprensión

1. ¿Qué pedido tardío perderías usando solo fechas mayores que la marca del 15 de noviembre?
2. ¿Cómo ayuda el upsert del 191 si `P203` ya existe cuando vuelves a revisar la ventana?
