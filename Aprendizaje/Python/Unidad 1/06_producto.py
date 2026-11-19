
nom = input("Ingrese el nombre del producto: ")
precio = float(input("Ingrese el precio del producto: "))
cantidad = int(input("Ingrese la cantidad del producto: "))

producto = {"nombre": nom, "precio": precio, "cantidad": cantidad}

print("Producto:", producto["nombre"])
print("Precio:", producto["precio"])
print("Cantidad:", producto["cantidad"])
print("Total:", producto["precio"] * producto["cantidad"])
