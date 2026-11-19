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
    completos = tabla.dropna(subset=['cantidad_num', 'precio_num'])
    pendientes = (tabla['cantidad_num'].isna()) | (tabla['precio_num'].isna())
    print(f'\n Datos completos: \n{completos}')
    print(f'\n Datos pendientes: \n{tabla[pendientes]}')
    print(f'\nCantidades de filas originales: {tabla.shape[0]}')
    print(f'Cantidades de filas completas: {completos.shape[0]}')
    print(f'Cantidades de filas pendientes: {tabla[pendientes].shape[0]}')
    print(f'Comprobación completos + pendientes: {completos.shape[0]+tabla[pendientes].shape[0]}')
    completos['importe'] = completos['precio'].astype('float64') * completos['cantidad'].astype('int64')
    importes_sum = completos['importe'].sum()
    print(completos)
    print(f'Subtotal de filas completas: ${importes_sum}')
except FileNotFoundError:
    print('Archivo no encontrado')
