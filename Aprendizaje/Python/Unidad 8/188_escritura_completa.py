from pathlib import Path
from tempfile import TemporaryDirectory
import json

def aplanar_pedidos(datos):
    filas = []

    origen = datos.get("origen")
    if not origen:
        raise ValueError("Campo de origen sin datos")

    if "pedidos" not in datos:
        raise ValueError("Falta la clave pedidos")

    for pedido in datos["pedidos"]:
        pedido_id = pedido.get("pedido_id")
        if not pedido_id:
            raise ValueError("Campo de identificador de pedido sin datos")
        if "detalles" not in pedido:
            raise ValueError("Falta la clave detalles")

        canal = pedido.get("canal", "sin_canal")

        detalles = pedido.get("detalles", [])

        for detalle in detalles:
            producto_id = detalle.get("producto_id")
            if not producto_id:
                raise ValueError("Campo de ifentificador de producto sin datos")

            cantidad = detalle.get("cantidad")
            if cantidad is None:
                raise ValueError("Campo de cantidad sin datos")

            filas.append({
                "origen": origen,
                "pedido_id": pedido_id,
                "canal": canal,
                "producto_id": producto_id,
                "cantidad": cantidad,
            })

    return filas

def guardar_json_completo(destino, datos):
    destino.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destino.parent) as carpeta:
        temporal = Path(carpeta) / "salida.json"
        with open(temporal, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, ensure_ascii=False, indent=2)
        temporal.replace(destino)

if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    fecha = "2026-11-11"
    ruta_bruto = base_dir / "188_datos" / "bruto" / f"fecha={fecha}" / "pedidos.json"
    ruta_procesado = base_dir / "188_datos" / "procesado" / f"fecha={fecha}" / "filas.json"

    print("--- Preparando entorno y leyendo JSON bruto ---")

    with open(ruta_bruto, "r", encoding="utf-8") as f:
        datos_json = json.load(f)

    filas_aplanadas = aplanar_pedidos(datos_json)

    guardar_json_completo(ruta_procesado, filas_aplanadas)
    print(f"Archivo procesado guardado exitosamente en: {ruta_procesado}")

    with open(ruta_procesado, "r", encoding="utf-8") as f:
        contenido_guardado = json.load(f)
    print(f"Filas leídas desde el archivo final: {len(contenido_guardado)} filas encontradas.")

    assert contenido_guardado == filas_aplanadas

    print("--- Probando robustez ante errores de serialización (TypeError) ---")
    antes = ruta_procesado.read_bytes()
    datos_invalidos = [{"cantidad":2}, {"cantidad": {1, 2}}]

    try:
        guardar_json_completo(ruta_procesado, datos_invalidos)
    except TypeError as e:
        print(f"TypeError capturado correctamente fuera de la función: {e}")

    despues = ruta_procesado.read_bytes()

    assert despues == antes, "Error de atomicidad, el archivo destino fue modificado a pesar del fallo"
    print("¡Verificación exitosa! destino.read_bytes() == antes. El archivo quedó intacto.")
