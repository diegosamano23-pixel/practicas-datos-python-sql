import pandas as pd

productos = pd.DataFrame([{'nombre': 'Pluma', 'cantidad':10, 'precio':12.50},
         {'nombre': 'Cuaderno', 'cantidad':5, 'precio':35.90},
         {'nombre': 'Borrador', 'cantidad':8, 'precio':7.00}])

productos["importe"] = productos["cantidad"] * productos["precio"]

importe_mayor = productos["importe"] > 100
print(importe_mayor)

productos_importe_mayor = productos[importe_mayor]
print(productos_importe_mayor)
print(productos_importe_mayor.shape)
print(productos_importe_mayor["importe"].sum())
print(productos.shape)
