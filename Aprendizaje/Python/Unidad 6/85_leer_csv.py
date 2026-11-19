import pandas as pd
try:
    tabla = pd.read_csv('productos.csv')

    print(tabla)
    # Mostrar las dos primeras filas
    print(tabla.head(2))
    #Mostrar nombres de columnas y las dimensiones iniciales
    print(tabla.columns)
    print(tabla.shape)
    # Calcular columna importe
    tabla['importe'] = tabla['precio']*tabla['cantidad']
    print(tabla)
    print(tabla['importe'].sum())
except FileNotFoundError:
    print("No se encontró el archivo.")
