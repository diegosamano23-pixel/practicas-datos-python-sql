import json
from urllib.request import urlopen
from urllib.error import URLError
import extraer_clima
import logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s:%(message)s')

def main():
    with open("config_clima.json", "r", encoding="utf-8") as archivo:
        url = json.load(archivo)
        url = url["url"]
    if not url:
        logging.error(" No se proporcionó una URL.")
        return
    else:
        try:
            with urlopen(url, timeout=20) as respuesta:
                datos = json.load(respuesta)
                temperatura, intervalo, fecha = extraer_clima.obtener_datos(datos)

            print(f"Fecha y hora del dato: {fecha}")
            print(f"Temperatura: {temperatura}")
            print(f"Intervalo: {intervalo}")

        except URLError:
            logging.error(" Falló la conexión a la URL")

if __name__ == "__main__":
    main()
