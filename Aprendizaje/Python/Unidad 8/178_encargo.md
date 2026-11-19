# Ejercicio 178. Contrato de una API

En el 177 el pipeline hablaba con PostgreSQL. Ahora vas a leer una API como fuente de datos. Un **endpoint** es la dirección a la que envías una petición. El **contrato de la API** indica qué parámetros acepta y qué forma tiene la respuesta. El **estado HTTP** indica el resultado de la petición y el **esquema** describe los campos y sus tipos. Un HTTP 200 indica que la petición tuvo éxito, pero tu programa todavía debe comprobar que la respuesta trae los datos que necesita.

## Ejemplo

Guarda el ejemplo como `ejemplo_api_178.py` en Unidad 8. `json` y `urllib` vienen con Python. Usa el mismo entorno virtual, sin instalar otro paquete.

```python
import json
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

url = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=19.43&longitude=-99.13&current=wind_speed_10m"
)

try:
    with urlopen(url, timeout=5) as respuesta:
        estado = respuesta.status
        datos = json.load(respuesta)
except HTTPError as error:
    print(f"Error HTTP {error.code}")
except (URLError, TimeoutError) as error:
    print(f"No se pudo completar la petición: {error}")
except json.JSONDecodeError:
    print("La respuesta no contiene JSON válido")
else:
    print(f"HTTP {estado}")
    print(datos["current"])
```

- `urlopen(url, timeout=5)` pide la URL y configura un límite de cinco segundos para operaciones de espera, como conectar o leer del socket. `respuesta.status` es el estado HTTP recibido. `json.load(respuesta)` lee el contenido y lo convierte en objetos de Python.
- `HTTPError` indica una respuesta de error del servidor. `error.code` contiene su estado. Pon ese `except` antes de `URLError`, porque `HTTPError` es una clase más específica.
- `URLError` y `TimeoutError` cubren fallas de conexión y de espera. `json.JSONDecodeError` indica que el contenido no se pudo interpretar como JSON. El bloque `else` se ejecuta si el `try` termina sin excepción.

[Documentación de Python sobre urllib.request](https://docs.python.org/3.14/library/urllib.request.html#urllib.request.urlopen). [Documentación de Python sobre urllib.error](https://docs.python.org/3.14/library/urllib.error.html).

Desde PowerShell en Unidad 8, ejecuta el ejemplo. Debe mostrar `HTTP 200` y los datos actuales del viento. El valor puede cambiar entre ejecuciones.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_api_178.py
```

## Tu práctica

1. Crea `178_contrato_api.py`. Usa el endpoint `/v1/forecast` de Open-Meteo y consulta las coordenadas de Culiacán con `latitude=24.81&longitude=-107.39&current=temperature_2m`. El parámetro `current` elige la variable actual. [Documentación de Open-Meteo](https://open-meteo.com/en/docs).
2. Reutiliza `urlopen`, `timeout=5`, `respuesta.status` y `json.load`. Maneja el error HTTP mostrando su código y distingue problemas de conexión o espera y respuestas que no sean JSON válido.
3. Escribe `extraer_temperatura(datos)`. Comprueba que `datos` y su campo `current` sean diccionarios y que `temperature_2m` sea un `int` o `float`. Usa `isinstance(valor, dict)` para los diccionarios. Una comprobación como `type(valor) in (int, float)` acepta números y deja fuera booleanos. Si falta un campo o tiene otro tipo, lanza `ValueError` con un mensaje que identifique el campo. Muestra la temperatura solo cuando sea válida. Puedes validar el esquema en el `else` del bloque de la petición y manejar ahí su `ValueError`.
4. Comprueba tres casos. Ejecuta con la URL válida y confirma `HTTP 200` y una temperatura numérica. Cambia temporalmente la latitud a `200` y comprueba que se reporta `HTTP 400`. Luego restaura la latitud. Prueba también tu función con `{"current": {}}` y verifica que produce el error del esquema sin hacer una llamada a internet.

```powershell
& "..\.venv\Scripts\python.exe" .\178_contrato_api.py
```

## Preguntas de comprensión

1. Si obtienes HTTP 200 y `current` viene vacío, ¿qué parte del contrato falla y qué debería mostrar tu programa?
2. ¿En qué se diferencia recibir un HTTP 400 de que se agote el tiempo de espera?
