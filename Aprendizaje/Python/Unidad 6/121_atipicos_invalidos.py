import pandas as pd
import matplotlib.pyplot as plt

try:
    ventas = pd.read_csv('121_ventas_revision.csv')
    regla = ventas['importe'] > 0
    print(f"Fila que tiene un dato inválido:\n {ventas[~regla]}")
    ventas['importe_revisado'] = ventas['importe']
    ventas.loc[~regla, 'importe_revisado'] = 140
    print(ventas)
    print(f"Cantidad de registros: {ventas['importe_revisado'].count()}")
    print(f"Suma de importes revisados: {ventas['importe_revisado'].sum()}")
    print(f"Media para importes revisados: {ventas['importe_revisado'].mean()}")
    print(f"Mediana para importes revisados: {ventas['importe_revisado'].median()}")
    print("------------------------------------------------\n Cálculo para importes sin el pedido mayorista \n")
    ventas_sin_mayor = ventas[ventas['pedido_id'] != 9]
    print(f"Cantidad de registros: {ventas_sin_mayor['importe_revisado'].count()}")
    print(f"Suma de importes revisados: {ventas_sin_mayor['importe_revisado'].sum()}")
    print(f"Media para importes revisados: {ventas_sin_mayor['importe_revisado'].mean()}")
    print(f"Mediana para importes revisados: {ventas_sin_mayor['importe_revisado'].median()}")

    ventas.to_csv("121_ventas_revisadas.csv", index=False, encoding="utf-8")
    plt.boxplot(ventas['importe_revisado'], tick_labels = ['importe_revisado'])
    plt.title("Caja de importes revisados - Datos de práctica \n (121_ventas_revision.csv)")
    plt.ylabel("Importe (Unidad monetaria)")
    plt.tight_layout()
    plt.savefig("121_boxplot_revisado.png")
    plt.show()

except FileNotFoundError:
    print("No se encontró el archivo")
