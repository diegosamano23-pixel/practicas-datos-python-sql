import json
import os
import urllib.request
from io import BytesIO

def consultar_pedidos(url):
    token = os.getenv("PEDIDOS_TOKEN")
    if not token or token.strip() == "":
            raise ValueError("La variable de entorno PEDIDOS_TOKEN es requerida")
    encabezados = {"Authorization": f"Bearer {token}"}
    peticion = urllib.request.Request(url, headers=encabezados)

    with urllib.request.urlopen(peticion, timeout=5) as respuesta:
          return json.load(respuesta)
