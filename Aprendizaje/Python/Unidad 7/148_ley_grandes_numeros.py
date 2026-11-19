import numpy as np

rng = np.random.default_rng(123)
tiradas = rng.integers(1, 7, size = 10000)

tamaños = [5, 10, 100, 1000, 10000]

for n in tamaños:
    secuencia_n = tiradas[:n]
    print("Tamaño: ", n)
    print(f"Media: {np.mean(secuencia_n):.4f} ")
    print(f"Distancia a la esperanza: {abs(np.mean(secuencia_n)-3.5):.4f} ")
