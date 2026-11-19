from hashlib import sha256
from uuid import uuid4
import json
from tempfile import TemporaryDirectory
from pathlib import Path

def guardar_json_completo(destino, datos):
    destino.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destino.parent) as carpeta:
        temporal = Path(carpeta) / "salida.json"
        with open(temporal, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=2)
        temporal.replace(destino)

def registrar_carga(archivo, ruta_historial):
    """
    Registra la carga de un archivo validando su identidad mediante un hash SHA-256.
    - archivo: Objeto Path que apunta al archivo a registrar.
    - ruta_historial: Objeto Path que apunta al archivo JSON donde se almacena el historial.
    """

    contenido_bytes = archivo.read_bytes()
    huella = sha256(contenido_bytes).hexdigest()
    nombre_archivo = archivo.name

    if ruta_historial.exists():
        with open(ruta_historial, "r", encoding="utf-8") as f:
            historial = json.load(f)
    else:
        historial = []

    repetido = any(registro["huella"] == huella for registro in historial)
    ejecucion_id = str(uuid4())

    registro_nuevo = {
        "archivo": nombre_archivo,
        "huella": huella,
        "ejecucion_id": ejecucion_id,
        "repetido": repetido
    }
    historial.append(registro_nuevo)
    guardar_json_completo(ruta_historial, historial)

    return registro_nuevo

if __name__ == "__main__":
    with TemporaryDirectory() as temp_dir:
        carpeta_prueba = Path(temp_dir)
        ruta_historial = carpeta_prueba / "historial.json"

        archivo_pedidos = carpeta_prueba / "pedidos.json"
        archivo_copia = carpeta_prueba / "copia.json"

        print("--- Ejecutando demostración y pruebas de identidad ---")

        archivo_pedidos.write_bytes(b'{"cantidad": 2}')
        res_1 = registrar_carga(archivo_pedidos, ruta_historial)

        archivo_copia.write_bytes(b'{"cantidad": 2}')
        res_2 = registrar_carga(archivo_copia, ruta_historial)

        archivo_pedidos.write_bytes(b'{"cantidad": 3}')
        res_2 = registrar_carga(archivo_pedidos, ruta_historial)

        with open(ruta_historial, "r", encoding="utf-8") as f:
            historial_final = json.load(f)

        repetidos_obtenidos = [r["repetido"] for r in historial_final]
        print(f"Lista de repetidos obtenida: {repetidos_obtenidos} (Esperado: [False, True, False])")

        print("\nDetalle de ejecuciones registradas:")
        for i, reg in enumerate(historial_final, 1):
            print(f"  Intento {i} | Archivo: {reg['archivo']} | Huella: {reg['huella'][:10]}... | ID: {reg['ejecucion_id']} | Repetido: {reg['repetido']}")
