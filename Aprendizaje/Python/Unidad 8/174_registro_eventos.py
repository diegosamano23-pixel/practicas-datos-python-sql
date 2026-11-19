import logging
from uuid import uuid4
import os

def leer_configuracion():
    archivo = os.getenv("PEDIDOS_ARCHIVO")
    token = os.getenv("PEDIDOS_TOKEN")

    return archivo, token


if __name__ == "__main__":
    logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    )
    ejecucion_id = uuid4()

    logging.info("[%s] Iniciando la ejecución del procesamiento de pedidos", ejecucion_id)

    archivo, token = leer_configuracion()

    if archivo is None or not archivo.strip():
        logging.error("[%s] Debes configurar la variable de entorno PEDIDOS_ARCHIVO", ejecucion_id)
        exit(1)

    if token is None or not token.strip():
        logging.error("[%s] Debes configurar la variable de entorno PEDIDOS_TOKEN", ejecucion_id)
        exit(1)

    logging.info(f"[%s] Archivo seleccionado: %s", ejecucion_id, archivo)
    logging.info("[%s] Token configurado correctamente", ejecucion_id)
