import pandas as pd

productos = pd.DataFrame([{'nombre': 'Pluma', 'cantidad':10, 'precio':12.50},
         {'nombre': 'Cuaderno', 'cantidad':5, 'precio':35.90},
         {'nombre': 'Borrador', 'cantidad':8, 'precio':7.00}])

productos["importe"] = productos["cantidad"] * productos["precio"]

filtro_A = (productos["importe"] > 100) & (productos["cantidad"] >= 8)
filtro_B = (productos["precio"] > 30) | (productos["cantidad"] >= 10)

print(f"Filtro A: \n {filtro_A}")
print(f"\nProductos seleccionados A: \n{productos[filtro_A]}")
print(f"\nSuma de importes: {productos[filtro_A]["importe"].sum()}")
print(f"Filtro B: \n {filtro_B}")
print(f"\nProductos seleccionados B: \n{productos[filtro_B]}")
print(f"\nSuma de importes: {productos[filtro_B]["importe"].sum()}")
