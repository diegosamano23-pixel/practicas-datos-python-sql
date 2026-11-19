import csv

i = 0

with open("ventas_ejemplo.csv", newline="", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    for producto in lector:
        print(f"Producto: {producto['producto']}, Categoria: {producto['categoria']}, Cantidad: {producto['cantidad']}, Precio: {producto['precio_unitario']}")
        i += 1

print(f"Total de productos: {i}")
