import pandas as pd

productos = pd.DataFrame([{'nombre': 'Pluma', 'cantidad':10, 'precio':12.50},
         {'nombre': 'Cuaderno', 'cantidad':5, 'precio':35.90},
         {'nombre': 'Borrador', 'cantidad':8, 'precio':7.00}])

productos["importe"] = productos["cantidad"] * productos["precio"]

print(productos)

print(productos[["nombre", "importe"]])

suma = productos["importe"].sum()

print(f"La suma de los importes es de: ${suma}")

print(f"Las dimensiones de la tabla son de: {productos.shape}")
