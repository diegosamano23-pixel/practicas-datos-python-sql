import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

try:
    ventas = pd.read_csv("ventas_categorias.csv")
    print(ventas.shape)
    print(ventas.dtypes)
    print(f'Cantidades ausentes: {ventas.isna().sum()}')
    descripcion = ventas['importe'].describe()
    print(descripcion)
    print(ventas["categoria"].value_counts(dropna=False))
    print(ventas["importe"].quantile([0.25, 0.5, 0.75]))
    ventas_cat = ventas.groupby('categoria', as_index= False)['importe'].describe()
    print(ventas_cat)

except FileNotFoundError:
    print("No se encontró el archivo")
