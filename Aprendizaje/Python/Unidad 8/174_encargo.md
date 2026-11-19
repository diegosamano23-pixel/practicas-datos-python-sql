# Ejercicio 174. Registro de eventos con logging

En el 173, el programa informaba si podía arrancar. Cuando un pipeline corre varias veces, cada mensaje debe permitir saber qué ocurrió, cuándo ocurrió y en cuál ejecución. Un **log** o registro de eventos es una serie de mensajes sobre lo que pasó en el programa. El **nivel** clasifica el mensaje, y un **identificador de ejecución** permite reunir los eventos de una misma corrida.

## Ejemplo

Guarda el bloque como `ejemplo_logging.py` en Unidad 8 y ejecútalo desde esa carpeta en PowerShell con `py .\ejemplo_logging.py`. `logging` y `uuid` vienen con Python.

```python
import logging
from uuid import uuid4

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

ejecucion_id = uuid4()

logging.info("[%s] Inicio de revisión del inventario", ejecucion_id)
logging.debug("[%s] Revisando columna cantidad", ejecucion_id)
logging.error("[%s] Falta la columna cantidad", ejecucion_id)
```

- `logging.basicConfig()` configura el nivel mínimo y la presentación de los mensajes. Con `level=logging.INFO` se muestran `INFO` y `ERROR`. `DEBUG` queda por debajo del mínimo. `INFO` sirve para eventos normales y `ERROR` para fallas.
- En `format`, `%(asctime)s` se reemplaza por la fecha y hora del evento, `%(levelname)s` por el nivel y `%(message)s` por el mensaje.
- `uuid4()` devuelve un identificador aleatorio. Se llama una vez por ejecución. `logging.info("... %s ...", ejecucion_id)` recibe el mensaje y el dato que coloca en `%s`. Ambos mensajes visibles deben llevar el mismo identificador.

[Python, guía de logging](https://docs.python.org/3.14/howto/logging.html). [Python, uuid4](https://docs.python.org/3.14/library/uuid.html#uuid.uuid4).

## Tu práctica

1. Crea `174_registro_eventos.py` en Unidad 8. Reutiliza la lectura y validación de `PEDIDOS_ARCHIVO` y `PEDIDOS_TOKEN` del 173.
2. Configura `logging` y genera el identificador una vez por ejecución. Usa el mismo identificador en todos los eventos. Mantén la fecha y hora, el nivel y el mensaje en cada línea.
3. Registra el inicio con `INFO`. Si falta un valor o está vacío o en blanco, registra un `ERROR` que nombre la variable y termina la ejecución. Con ambos valores válidos, usa `INFO` para registrar el archivo seleccionado y que el token está configurado. Muestra únicamente la confirmación del token.
4. Ejecuta ambos casos desde PowerShell en Unidad 8. Verifica que el identificador coincide entre los eventos de una corrida y cambia entre corridas. Confirma que la salida no contiene el valor ficticio del token.

```powershell
$env:PEDIDOS_ARCHIVO = "172_pedidos.txt"
Remove-Item Env:PEDIDOS_TOKEN -ErrorAction SilentlyContinue
py .\174_registro_eventos.py

$env:PEDIDOS_TOKEN = "token_de_prueba"
py .\174_registro_eventos.py
```

## Preguntas de comprensión

1. Si generas un identificador nuevo para cada mensaje, ¿qué información perderías al revisar los registros?
2. ¿Por qué la falta de `PEDIDOS_TOKEN` se registra como `ERROR` y el inicio del programa como `INFO`?
