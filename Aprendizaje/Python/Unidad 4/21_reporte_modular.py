import calculos_producto
import json

try:
    with open("productos.json", "r", encoding="utf-8") as archivo:
        producto = json.load(archivo)
        importes, s = calculos_producto.calcular_totales(producto)
    print(f"El total de productos es de: {s}")
    print(f"El total de los importes es de: ${importes}")
except FileNotFoundError:
    print("Archivo no encontrado.")
