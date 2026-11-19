import numpy as np

cantidades = [10, 5, 8, 6]
precios = [12.5, 35.9, 7, 15]

valores_cantidad = np.array(cantidades)
print(valores_cantidad)
print(type(valores_cantidad))
print(valores_cantidad.shape)
print(valores_cantidad.dtype)
valores_precios = np.array(precios)
print(valores_precios)
print(type(valores_precios))
print(valores_precios.shape)
print(valores_precios.dtype)
