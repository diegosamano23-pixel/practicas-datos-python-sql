import csv
i = 0
j = 0

with open("ventas_con_errores.csv", newline="", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    for producto in lector:
        try:
            cantidad_producto = int(producto['cantidad'])
        except ValueError:
            print(f"El producto {producto['producto']} no es un entero válido. Se omitirá de la lista.")
            j += 1
            continue
        try:
            precio_producto = float(producto['precio_unitario'])
        except ValueError:
            print(f"El precio del producto {producto['producto']} no es un número válido. Se omitirá de la lista.")
            j += 1
            continue
        if cantidad_producto == 0:
            print(f"El producto {producto['producto']} falla por motivo: tiene 0 de cantidad. Se omitirá de la lista.")
            j += 1
            continue
        elif cantidad_producto < 0:
            print(f"El producto {producto['producto']} falla por motivo: tiene menos de 0 de cantidad. Se omitirá de la lista.")
            j += 1
            continue
        elif precio_producto == 0:
            print(f"El producto {producto['producto']} falla por motivo: tiene un precio de 0. Se omitirá de la lista.")
            j += 1
            continue
        elif precio_producto < 0:
            print(f"El producto {producto['producto']} falla por motivo: tiene un precio menor a 0. Se omitirá de la lista.")
            j += 1
            continue
        i += 1

    print(f"Total de productos inválidos: {j}")
    print(f"Total de productos válidos: {i}")
