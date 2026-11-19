import numpy as np

cantidades = [10, 5, 0, 8, 6]
precios = [12.5, 20, 35.9, 7, 15]

v_cantidades = np.array(cantidades)
v_precios = np.array(precios)

importes = v_cantidades*v_precios
mascara = importes >= 100
etiquetas = np.where(mascara, "Importe_Alto", "Importe_Bajo")
print(importes)
print(mascara)
print(etiquetas)
print(importes[mascara])
print(importes[mascara].sum())
