import numpy as np

matriz_envios = np.array([
    [3, 4],  # A
    [6, 2],  # B
    [0, 0],  # C
])

coeficientes = np.array([2, 0.5])
base = 5

# Se espera un shape de (3, 2) para matriz_envios y (2,) para coeficientes y (3,) para el resultado

def estimar_tiempos(matriz, coeficientes, base):
    if matriz is not None:
        return matriz @ coeficientes + base
    else:
        return None

tiempos = estimar_tiempos(matriz_envios, coeficientes, base)

print(np.shape(matriz_envios))
print(np.shape(coeficientes))
print(tiempos)
print(np.shape(tiempos))

for indice, tiempo in enumerate(tiempos, start = 0):
    letra = chr(65 + indice)

    print(f"Envio {letra} tiene una estimación ilustrativa de: {tiempos[indice]:.2f} minutos")

matriz_envios2 = np.array([
    [3, 4],  # A
    [6, 2],  # B
    [0, 0],  # C
    [8, 6],  # D
])

tiempos = estimar_tiempos(matriz_envios2, coeficientes, base)

print(np.shape(matriz_envios2))
print(np.shape(coeficientes))
print(tiempos)
print(np.shape(tiempos))

for indice, tiempo in enumerate(tiempos, start = 0):
    letra = chr(65 + indice)

    print(f"Envio {letra} tiene una estimación ilustrativa de: {tiempos[indice]:.2f} minutos")
