import matplotlib.pyplot as plt
import pandas as pd

try:
    ventas = pd.read_csv("ventas_diarias.csv")
    ventas['fecha'] = pd.to_datetime(ventas['fecha'], format="%Y-%m-%d", errors="coerce")
    ventas_orden = ventas.groupby('fecha', as_index=False)['importe'].sum().sort_values('fecha', ascending= True)
    importe_org = ventas['importe'].sum()
    importe_res = ventas_orden['importe'].sum()
    print(ventas_orden)
    print(f"Importe total archivo original: ${importe_org}")
    print(f"Importe total archivo resumen: ${importe_res}")
    if importe_org == importe_res:
        print("Los totales coinciden")
        plt.plot(ventas_orden['fecha'], ventas_orden['importe'], marker="o")
        plt.title("Fecha contra importe diario - Datos de práctica (ventas_diarias.csv)")
        plt.xlabel("Fecha")
        plt.ylabel("Importe (Unidades monetarias)")
        plt.xticks(rotation = 45)
        plt.tight_layout()
        plt.savefig("linea_importes_diarios.png")
        plt.show()
    else:
        print("Los totales no coinciden")

except FileNotFoundError:
    print("Archivo no encontrado")
