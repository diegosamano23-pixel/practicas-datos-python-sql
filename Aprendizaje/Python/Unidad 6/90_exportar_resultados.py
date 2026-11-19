import pandas as pd

try:
    tabla = pd.read_csv(
        'productos_reglas.csv',
        dtype = {'cantidad':'string', 'precio':'string'}
    )
    cantidad_num = pd.to_numeric(
        tabla['cantidad'],
        errors= 'coerce',
    )
    precio_num = pd.to_numeric(
        tabla['precio'],
        errors= 'coerce',
    )
    tabla['cantidad_num'] = cantidad_num
    tabla['precio_num'] = precio_num
    mascara = ((tabla['cantidad_num'] >= 0) & (tabla['cantidad_num']%1 == 0) & tabla['cantidad_num'].notna()
               & (tabla['precio_num'] > 0) & tabla['precio_num'].notna())
    aceptados = tabla[mascara]
    pendientes = tabla[~mascara]
    print(f'\n Tabla de aceptados: \n{aceptados}')
    print(f'Cantidad de filas: {aceptados.shape[0]}')
    print(f'\n Tabla de pendientes: \n{pendientes}')
    print(f'Cantidad de filas: {pendientes.shape[0]}')
    print(f'Cantidad filas originales: {tabla.shape[0]}')
    print(f'Comprobación aceptados + pendientes: {aceptados.shape[0]+pendientes.shape[0]}')
    if (aceptados.shape[0]+pendientes.shape[0] == tabla.shape[0]):
        print("Sí coincide la suma de aceptados más pendientes.")
        aceptados['importe'] = aceptados['cantidad_num'] * aceptados['precio_num']
        print(aceptados)
        print(f'Subtotal de filas completas: ${aceptados['importe'].sum()}')
        aceptados.to_csv(
            'productos_aceptados.csv',
            index = False,
            encoding='utf-8',
        )
        pendientes.to_csv(
            'productos_pendientes.csv',
            index=False,
            encoding='utf-8',
        )
        try:
            productos_aceptados = pd.read_csv('productos_aceptados.csv')
            productos_pendientes = pd.read_csv('productos_pendientes.csv')
            print(productos_aceptados)
            print(productos_aceptados.columns)
            print(productos_aceptados.shape[0])
            print(productos_pendientes)
            print(productos_pendientes.shape[0])
            print(productos_pendientes.columns)
            if (productos_aceptados.shape[0]+productos_pendientes.shape[0] == tabla.shape[0]):
                print("Comprobado que las tablas generadas son correctas. ")
        except FileNotFoundError:
            print("Sin archivos de productos aceptados o pendientes")
    else:
        print("No coincide la suma de aceptados más pendientes.")
except FileNotFoundError:
    print('Archivo no encontrado. ')
