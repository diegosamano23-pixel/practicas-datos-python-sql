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

print(orden)
#Imprimir la fila con la etiqueta de 0
print(orden.loc[0])
#Imprimir la fila con la posición de 0
print(orden.iloc[0])
#Imprimir lo que se encuentre en la fila 0, columna 0
print(orden.iloc[0,0])
