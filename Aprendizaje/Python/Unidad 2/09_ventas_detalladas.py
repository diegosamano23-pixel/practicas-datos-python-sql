ventas = [
    {"producto": "Cuaderno", "cantidad": 2, "precio": 25},
    {"producto": "Lápiz", "cantidad": 3, "precio": 10},
    {"producto": "Botella", "cantidad": 1, "precio": 80}
]
s = 0
for venta in ventas:
    total = venta["cantidad"] * venta["precio"]
    s += total
    print(f"Producto: {venta['producto']}, Cantidad: {venta['cantidad']}, Precio: {venta['precio']}, Total: {total}")

print(f"Total de ventas: {s}")
