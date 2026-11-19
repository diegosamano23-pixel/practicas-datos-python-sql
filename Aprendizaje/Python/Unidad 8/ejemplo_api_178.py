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
