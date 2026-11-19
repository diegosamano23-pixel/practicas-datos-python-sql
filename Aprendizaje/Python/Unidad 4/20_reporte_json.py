import json
def total_json(productos):
    total_importe = 0
    s = 0
    for dato in productos:
        total_importe += dato['cantidad']*dato['precio']
        s += 1
    return total_importe, s
try:
    with open("productos.json", "r", encoding="utf-8") as archivo:
        total_importe, s = total_json(json.load(archivo))

    print(f"El total de productos es: {s}")
    print(f"La suma de los importes es: ${total_importe}")

except FileNotFoundError:
    print("No se encontró el archivo")
