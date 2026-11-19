import pandas as pd

try:
    ventas = pd.read_csv('tabla_ventas_categoria.csv')
    largo = ventas.melt(
        id_vars = 'categoria',
        value_vars=['1996-07', '1996-08'],
        var_name='periodo',
        value_name= 'importe'
    ).sort_values(['periodo', 'categoria'], ascending=[True, True])
    print(largo)
    print(largo.shape[0])
    print(largo['importe'].count())
    print(largo.shape[0]-largo['importe'].count())
    print(f"Total de importe con tabla ancha: ${ventas['1996-07'].sum()+ventas['1996-08'].sum()}")
    print(f"Total de importe con tabla larga: ${largo['importe'].sum()}")
    largo.to_csv('ventas_formato_largo.csv', index=False, encoding='utf-8')
except FileNotFoundError:
    print("Archivo no encontrado")
