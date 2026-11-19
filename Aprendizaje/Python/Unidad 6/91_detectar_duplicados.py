import pandas as pd

try:
    tabla = pd.read_csv('productos_duplicados.csv')
    mascara = tabla.duplicated(keep=False)
    print(tabla)
    print(tabla[mascara])
    tabla_sin_duplicados = tabla.drop_duplicates()
    print(tabla_sin_duplicados)
    ids_repetidos = tabla_sin_duplicados.duplicated(
        subset=['producto_id'],
        keep=False,
    )
    print(tabla_sin_duplicados[ids_repetidos])
except FileNotFoundError:
    print('No se encontró el archivo.')
