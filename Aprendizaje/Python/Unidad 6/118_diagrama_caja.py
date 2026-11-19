import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

try:
    datos = pd.read_csv("datos_ficticios.csv")
    importes = pd.Series(datos['importe'])
    generador = np.random.default_rng(42)
    dato_simulado = pd.DataFrame([500])
    dato_simulado.columns = ['importe']
    importes_dato_sim = pd.concat([importes, dato_simulado], ignore_index=True)
    print(importes_dato_sim)
    print("Cantidad de valores: ", importes_dato_sim.shape[0])
    print("Medianda: ", importes_dato_sim.median())
    plt.boxplot(importes_dato_sim, tick_labels = ["importe"])
    plt.title("Caja de importes - Datos de práctica (datos_ficticios.csv) - Valor añadido: 500")
    plt.ylabel("Importe (Unidad monetaria)")
    plt.tight_layout()
    plt.savefig("caja_importes.png")
    plt.show()

except FileNotFoundError:
    print("Archivo no encontrado.")
