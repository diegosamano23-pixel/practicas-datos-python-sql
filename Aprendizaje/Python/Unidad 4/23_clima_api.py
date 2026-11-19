import json
from urllib.request import urlopen
from urllib.error import URLError
import extraer_clima

url ="https://api.open-meteo.com/v1/forecast?latitude=28.63&longitude=-106.07&current=temperature_2m&timezone=America%2FChihuahua"

try:
    with urlopen(url, timeout=20) as respuesta:
        datos = json.load(respuesta)
        temperatura, intervalo, fecha = extraer_clima.obtener_datos(datos)

    print(f"Fecha y hora del dato: {fecha}")
    print(f"Temperatura: {temperatura}")
    print(f"Intervalo: {intervalo}")
except URLError:
    print("Falló la conexión a la URL")
