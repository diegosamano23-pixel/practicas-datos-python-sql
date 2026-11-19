import matplotlib.pyplot as plt
import pandas as pd

try:
    ventas = pd.read_csv('ventas_categorias.csv')
    importes_org = ventas['importe'].sum()
    ventas = ventas.groupby('categoria', as_index=False)['importe'].sum().sort_values(['importe'], ascending = False)
    importes_res = ventas['importe'].sum()
    categorias = ventas['categoria']
    importes = ventas['importe']
    print(ventas)
    print(f"Importe total en archivo original: ${importes_org}")
    print(f"Importe total en resumen: {importes_res}")
    if importes_org == importes_res:
        print("Coinciden los importes")
        plt.bar(categorias, importes, edgecolor = "black")
        plt.title("Importe por categoría - Datos de práctica de archivo: ventas_categorias.csv")
        plt.xlabel("Categoría")
        plt.ylabel("Importe total (Unidades monetarias)")
        plt.savefig("barras_importes_categoria.png")
        plt.show()
    else:
        print("No coinciden los importes")
except FileNotFoundError:
    print("Archivo no encontrado.")
