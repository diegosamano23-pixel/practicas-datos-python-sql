import numpy as np

cantidades = [10, 5, 8, 6]
precios = [12.5, 35.9, 7, 15]

v_cantidades = np.array(cantidades)
v_precios = np.array(precios)

print(v_cantidades)
print(f"Forma del vector cantidades: {v_cantidades.shape}")
print(v_precios)
print(f"Forma del vector precios: {v_precios.shape}")

importes = v_cantidades*v_precios
print(importes)
print(f"Total sin descuento: ${importes.sum()}")
precios_des = v_precios * 0.9
print(precios_des)
importes_total = precios_des * v_cantidades
print(f"Total con descueneto aplicado: ${importes_total.sum()}")
