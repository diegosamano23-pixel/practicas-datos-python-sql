import pandas as pd

productos = [{'nombre': 'Pluma', 'cantidad':10, 'precio':12.50},
         {'nombre': 'Cuaderno', 'cantidad':5, 'precio':35.90},
         {'nombre': 'Borrador', 'cantidad':8, 'precio':7.00}]

tabla = pd.DataFrame(productos)

print(tabla)
print(f"\nLas dimensiones son: {tabla.shape}")
print(tabla.columns)
print(tabla.head(2))
