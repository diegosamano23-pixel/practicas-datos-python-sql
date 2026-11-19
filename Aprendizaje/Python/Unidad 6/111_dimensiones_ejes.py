import numpy as np

ventas = np.array([
    [100, 150, 200],
    [80, 120, 90]
])

print(ventas)
print(ventas.shape)
print(ventas.ndim)
suma_mes = ventas.sum(axis=0)
print(suma_mes)
print(f'Suma de subtotales: ${suma_mes.sum()}')
suma_suc = ventas.sum(axis=1)
print(suma_suc)
print(f'Suma de subtotales: ${suma_suc.sum()}')
print(f'Suma de importes: ${ventas.sum()}')
