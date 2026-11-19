import pandas as pd

try:
    tabla = pd.read_csv('productos_texto.csv')
    nombre_limpio = tabla['nombre'].str.strip().str.upper()
    categoria_limpia = tabla['categoria'].str.strip().str.upper()
    tabla['nombre_limpio'] = nombre_limpio
    tabla['categoria_limpia'] = categoria_limpia
    tabla_sin_duplicados = tabla.drop_duplicates(
        subset=['producto_id','nombre_limpio','categoria_limpia','cantidad','precio'],
    )
    tabla_sin_duplicados['importe'] = tabla_sin_duplicados['cantidad'] * tabla_sin_duplicados['precio']
    resumen = tabla_sin_duplicados.groupby(
        'categoria_limpia',
        as_index=False
    )['importe'].sum().sort_values(['importe', 'categoria_limpia'], ascending=[False,True])
    if tabla_sin_duplicados['importe'].sum() == resumen['importe'].sum():
        print("Importe comprobado, sí coincide")
        print(resumen)
        print(resumen['importe'].sum())
        resumen.to_csv(
            'resumen_categorias.csv',
            index= False,
            encoding = 'utf-8',
        )
    else:
        print("No coinciden los importes")
except FileNotFoundError:
    print('No se encontró el archivo. ')
