import matplotlib.pyplot as plt
import pandas as pd
try:
    datos = pd.read_csv('datos_ficticios.csv')
    importes = datos['importe']
    bordes = [50, 80, 110, 140, 170, 200]

    plt.hist(importes, bordes, edgecolor="black")
    plt.title("Importes simulados")
    plt.xlabel("Importe (unidades monetarias)")
    plt.ylabel("Cantidad de registros")
    plt.savefig("histograma_importes.png")
    plt.show()
except FileNotFoundError:
    print("No se encontró el archivo")
