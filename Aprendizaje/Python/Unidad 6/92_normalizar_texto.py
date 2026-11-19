import pandas as pd

try:
    tabla = pd.read_csv('productos_texto.csv')
    nombre_limpio = tabla['nombre'].str.strip().str.upper()
    categoria_limpia = tabla['categoria'].str.strip().str.upper()
    print(nombre_limpio,categoria_limpia)
    tabla['nombre_limpio'] = nombre_limpio
    tabla['categoria_limpia'] = categoria_limpia
    tabla_sin_duplicados = tabla.drop_duplicates(
        subset=['producto_id','nombre_limpio','categoria_limpia','cantidad','precio'],
    )
    print(tabla_sin_duplicados)
except FileNotFoundError:
    print('No se encontró el archivo. ')
