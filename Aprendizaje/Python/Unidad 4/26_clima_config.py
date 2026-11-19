import importlib
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s:%(message)s')

clima_modulo = importlib.import_module("25_clima_api_main")

def main():
    try:
        clima_modulo.main()
    except FileNotFoundError:
        logging.error("No se encontró el archivo .json")

if __name__ == "__main__":
    main()
