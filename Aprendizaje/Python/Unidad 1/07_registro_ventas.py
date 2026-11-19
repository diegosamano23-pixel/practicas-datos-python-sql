nom = input("Ingrese el nombre del producto: ")
venta = float(input("Ingrese el monto de la venta: "))

producto = {"nombre": nom, "venta": venta}

with open("ventas.txt", "a") as archivo:
    archivo.write(producto["nombre"] + " - " + str(producto["venta"]) + "\n")

with open("ventas.txt", "r") as archivo:
    print(archivo.read())
