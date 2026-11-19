import pandas as pd

productos = [{'nombre': 'Pluma', 'cantidad':10, 'precio':12.50},
         {'nombre': 'Cuaderno', 'cantidad':5, 'precio':35.90},
         {'nombre': 'Borrador', 'cantidad':8, 'precio':7.00}]

tabla = pd.DataFrame(productos)

nombres = tabla["nombre"]
nombre_precio = tabla[["nombre", "precio"]]
nombres_data = tabla[["nombre"]]
print(nombres)
print(f"\n{type(nombres)}")
print(f"\n{nombres.shape}")
print(f"\n{nombre_precio}")
print(f"\n{type(nombre_precio)}")
print(f"\n{nombre_precio.shape}")
print(f"\n{nombres_data}")
print(f"\n{type(nombres_data)}")
print(f"\n{nombres_data.shape}")
print(tabla.shape)
