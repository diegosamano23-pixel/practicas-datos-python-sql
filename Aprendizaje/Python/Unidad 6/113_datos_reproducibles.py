import numpy as np
import pandas as pd

generador = np.random.default_rng(42)

tanda1 = generador.integers(low = 50, high = 201, size = 10)

generador_2 = np.random.default_rng(42)

tanda2 = generador_2.integers(low = 50, high = 201, size = 10)

comparador = np.array_equal(tanda1,tanda2)


tanda3 = generador.integers(low = 50, high = 201, size = 10)
comparador2 = np.array_equal(tanda1, tanda3)

tanda1 = pd.DataFrame(tanda1)
tanda1.columns =['importe']
tanda1.to_csv('datos_ficticios.csv', index=False, encoding='utf-8')
print("NOTA: DATOS SIMULADOS")
print(tanda1)
print(tanda1.shape)
print(tanda1.sum())
print(tanda2)
print(tanda3)
print(comparador)
print(comparador2)
