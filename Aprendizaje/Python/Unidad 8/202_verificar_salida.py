from pathlib import Path
import json

carpeta = Path(__file__).resolve().parent
archivo_procesado = carpeta / "199_datos/procesado/fecha=2026-11-11/filas.json"

assert archivo_procesado.exists(), "El archivo procesado no existe"

with open(archivo_procesado, "r", encoding="utf-8") as archivo:
    datos = json.load(archivo)

assert len(datos) == 5, "El conteo de filas no coincide"

origen_api = sum(1 for fila in datos if fila.get("origen") == "api_pedidos")
origen_csv = sum(1 for fila in datos if fila.get("origen") == "archivo_sucursal")
assert origen_api == 3, f"Se esperaban 3 filas de api_pedidos, hay {origen_api} filas"
assert origen_csv == 2, f"Se esperaban 2 filas de archivo_sucursal, hay {origen_csv} filas"

columnas_esperadas = {"origen", "pedido_id", "canal", "producto_id", "cantidad"}
assert all(
    set(fila.keys()) == columnas_esperadas for fila in datos
), "Alguna fila no tiene las columnas esperadas"
assert all(
    type(fila.get("cantidad")) is int for fila in datos
), "Todas las cantidades deben ser de tipo entero"

claves_unicas = {
    (fila.get("origen"), fila.get("pedido_id"), fila.get("producto_id"))
    for fila in datos
}
assert len(claves_unicas) == len(datos), "Existen claves (origen, pedido_id, producto_id) duplicadas"

print("Todas las comprobaciones pasaron correctamente")
