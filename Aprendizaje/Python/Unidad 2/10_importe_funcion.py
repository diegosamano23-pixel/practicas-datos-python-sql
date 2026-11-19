ventas = [
    {"producto": "Cuaderno", "cantidad": 2, "precio": 25},
    {"producto": "Lápiz", "cantidad": 3, "precio": 10},
    {"producto": "Botella", "cantidad": 1, "precio": 80}
]

def calcular_importe(cantidad, precio):
    return cantidad * precio

for venta in ventas:
    cantidad = venta["cantidad"]
    precio = venta["precio"]
    importe = calcular_importe(cantidad, precio)
    print(f"Producto: {venta['producto']}, Cantidad: {cantidad}, Precio: {precio}, Importe: {importe}")

print(f"Total de ventas: {sum(calcular_importe(venta['cantidad'], venta['precio']) for venta in ventas)}")
