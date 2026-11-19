parejas_precio = [(125, 10), (70, 2), (0, 0)]
parejas_cantidad = [(140, 35), (31.25, 12.50), (0, 0)]


def calcular_precio(importe, cantidad):
    if cantidad == 0 or cantidad is None:
        return None
    return importe / cantidad

def calcular_cantidad(importe, precio):
    if precio == 0 or precio is None:
        return None
    return importe / precio

for importe, cantidad in parejas_precio:
    print(f"Importe: {importe} MXN , Cantidad: {cantidad} piezas")
    precio = calcular_precio(importe, cantidad)
    if precio is not None:
        print(f"El precio unitario es de {precio:.2f} MXN/pieza.")
        print(f"Importe reconstruido: {cantidad * precio:.2f} MXN")
    else:
        print(f"No calculable")

for importe, precio in parejas_cantidad:
    print(f"Importe: {importe} MXN, Precio: {precio} MXN/pieza")
    cantidad = calcular_cantidad(importe, precio)
    if cantidad is not None:
        if cantidad.is_integer():
            print(f"La cantidad es de {int(cantidad)} piezas.")
        else:
            print("La cantidad no es un número entero, revisar los valores. Cantidad calculada: {:.2f}".format(cantidad))
        print(f"Importe reconstruido: {cantidad * precio:.2f} MXN")
    else:
        print(f"No calculable")
