import numpy as np

valores = np.array([125.0, np.nan, 56.0, 90.0])
mascara = np.isnan(valores)

print(valores)
print(mascara)
print(valores.sum())
print(f"Subtotal conocido: ${np.nansum(valores)}")

arreglo = np.array([0.1, 0.2])
print(arreglo.sum())
print(arreglo.sum() == 0.3)
print(np.isclose(arreglo.sum(),0.3))
print(f"{arreglo.sum():.2f}")
print(arreglo.sum())
