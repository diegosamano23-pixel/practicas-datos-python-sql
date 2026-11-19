import matplotlib.pyplot as plt
import pandas as pd

try:
    productos = pd.read_csv('productos.csv')
    print(productos)
    plt.scatter(productos['precio'], productos['cantidad'])
    plt.title("Dispersión precio-cantidad - Datos de práctica (productos.csv)")
    plt.xlabel("Precio de producto (Unidades monetarias)")
    plt.ylabel("Unidades del producto")
    plt.tight_layout()
    plt.savefig("dispersion_precio_cantidad.png")
    plt.show()
except FileNotFoundError:
    print("No se encontró el archivo.")
