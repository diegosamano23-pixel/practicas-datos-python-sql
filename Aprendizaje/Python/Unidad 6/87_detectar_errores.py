import pandas as pd

try:
    tabla = pd.read_csv(
    'productos_errores.csv',
    dtype={'cantidad':'string', 'precio':'string'}
    )
    cantidad_num = pd.to_numeric(
        tabla['cantidad'],
        errors = 'coerce',
    )
    precio_num = pd.to_numeric(
        tabla['precio'],
        errors = 'coerce',
    )
    tabla['cantidad_num'] = cantidad_num
    tabla['precio_num'] = precio_num
    print(tabla)
    # Condicional para mostrar los productos que no tienen cantidad o precio como números
    mascara = (tabla['cantidad_num'].isna()) | (tabla['precio_num'].isna())
    print(f'\n{mascara}')
    print(f'\n{tabla[mascara]}')
except FileNotFoundError:
    print('Archivo no encontrado')
