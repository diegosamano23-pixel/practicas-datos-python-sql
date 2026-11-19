import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

try:
    ventas = pd.read_csv('ventas_categorias.csv')
    ventas_cat = ventas.groupby('categoria', as_index= False)['importe'].sum().sort_values('importe', ascending= False)
    ventas_cat['porcentaje_importe'] = ventas_cat['importe'] / ventas_cat['importe'].sum() * 100
    print(ventas_cat)
    print(ventas_cat['importe'].sum())
    print(ventas_cat['porcentaje_importe'].sum())
    if np.isclose(ventas_cat['porcentaje_importe'].sum(), 100) == True:
        print("La suma de los porcentajes es aproximadamente 100")
        plt.bar(ventas_cat['categoria'], ventas_cat['importe'], color = "steelblue")
        plt.ylim(bottom = 0)
        plt.title("Importe total por categoría - Datos de práctica \n (ventas_categorias.csv)")
        plt.xlabel("Categoria")
        plt.ylabel("Importe (Unidad monetaria)")
        plt.tight_layout()
        plt.savefig("grafico_importes_claro.png")
        plt.show()
    else:
        print("La suma de los porcentajes no se aproxima a 100")
except FileNotFoundError:
    print("No se encontró el archivo.")
