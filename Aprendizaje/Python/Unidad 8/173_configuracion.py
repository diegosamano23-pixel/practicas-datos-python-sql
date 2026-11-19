import os

def leer_configuracion():
    archivo = os.getenv("PEDIDOS_ARCHIVO")
    token = os.getenv("PEDIDOS_TOKEN")

    if archivo is None or not archivo.strip():
        print("Error: Debes configurar la variable de entorno PEDIDOS_ARCHIVO")
        return None, None

    if token is None or not token.strip():
        print("Error: Debes configurar la variable de entorno PEDIDOS_TOKEN")
        return None, None

    print(f"Archivo seleccionado: {archivo}")
    print("Token configurado")

    return archivo, token

if __name__ == "__main__":
    leer_configuracion()
