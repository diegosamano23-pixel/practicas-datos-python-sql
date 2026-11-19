import pandas as pd

productos = pd.DataFrame([{'nombre': 'Pluma', 'cantidad':10, 'precio':12.50},
         {'nombre': 'Cuaderno', 'cantidad':5, 'precio':35.90},
         {'nombre': 'Borrador', 'cantidad':8, 'precio':7.00},
         {'nombre': 'Regla', 'cantidad':5,'precio':25.00}])

productos['importe'] = productos['precio']*productos['cantidad']
orden = productos.sort_values(
    by=['importe', 'nombre'],
    ascending=[False, True],
)
print(productos)
print(orden)
print(orden[['nombre', 'importe']].head(2))
