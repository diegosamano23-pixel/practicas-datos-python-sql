import json
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

url = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=24.81&longitude=-107.39&current=temperature_2m"
)

def extraer_temperatura(datos):
    if not isinstance(datos, dict) or datos is None:
        raise ValueError("Falló del campo de datos")
    current = datos.get("current")
    if not isinstance(current, dict) or current is None:
        raise ValueError("Falló el campo de 'current'")
    temperatura = current.get("temperature_2m")
    if not type(temperatura) in (int, float) or temperatura is None:
        raise ValueError("Falló el campo 'temperature_2m'")

    return temperatura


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
    try:
        temperatura = extraer_temperatura(datos)
        print(f"La temperatura es de: {temperatura} °C")
    except ValueError as error:
        print(error)
