import json

def total_json(productos):
    datos = json.loads(productos)
    total_importe = 0
    s = 0
    for dato in datos:
        total_importe += dato['cantidad']*dato['precio']
        s += 1
    return total_importe, s

lista = '[{"nombre":"Goma","cantidad":5,"precio":2},{"nombre":"Cuaderno","cantidad":2,"precio":25}]'
total_importe, s = total_json(lista)
print(f"El importe total de los productos es de: {total_importe}")
print(f"Cantidad de productos: {s}")
