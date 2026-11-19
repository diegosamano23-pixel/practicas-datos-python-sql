import json
from pathlib import Path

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

ruta = Path(__file__).resolve().parent / "182_pedidos.json"

with open(ruta, "r", encoding="utf-8") as f:
    datos_json = json.load(f)

resultado = aplanar_pedidos(datos_json)
for fila in resultado:
    print(fila)
