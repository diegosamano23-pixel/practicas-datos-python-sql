import pandas as pd
try:
    tabla = pd.read_csv(
        'productos.csv',
        dtype={'cantidad':'string', 'precio':'string'}
        )

    print(tabla.dtypes)

    # Convertir la columna de cantidades a enteros, y la columna de precio a tipo float
    tabla['cantidad'] = tabla['cantidad'].astype('int64')
    tabla['precio'] = tabla['precio'].astype('float64')
    print(tabla.dtypes)

    tabla['importe'] = tabla['cantidad'] * tabla['precio']
    print(tabla)
    print(f'La suma de sus importes es de: ${tabla['importe'].sum()}')
except FileNotFoundError:
    print('Archivo no encontrado.')
