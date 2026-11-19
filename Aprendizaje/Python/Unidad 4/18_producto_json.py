import json

nombre = input("Ingrese el nombre del producto: ")
while True:
    cantidad = input("Ingrese la cantidad del producto: ")
    try:
        cantidad = int(cantidad)
        if cantidad < 0:
            print("Ingrese una cantidad igual o mayor que 0")
        else:
            break
    except ValueError:
        print("Ingrese una cantidad válida. Mayor o igual que 0")
        print("-------------------------------------------------")
while True:
    precio = input("Ingrese el precio del producto: ")
    try:
        precio = float(precio)
        if precio <= 0:
            print("Ingrese un precio mayor que 0")
        else:
            break
    except ValueError:
        print("Ingrese un precio válido. Mayor que 0")
        print("-------------------------------------------------")
importe = cantidad * precio
lectura = {"nombre": nombre, "cantidad": cantidad, "precio": precio, "importe": importe}
texto = json.dumps(lectura)
print(texto)
