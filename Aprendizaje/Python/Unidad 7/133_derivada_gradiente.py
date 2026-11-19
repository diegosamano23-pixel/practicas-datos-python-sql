import numpy as np

estimacion = 8.0
real = 12.0
tasa = 0.1

parejas = [(8, 12), (14, 12), (12, 12)]

def calcular_error(estimacion, real):
    return (estimacion - real) ** 2

def calcular_gradiente(estimacion, real):
    return 2 * (estimacion - real)

print("Error calculado: ", calcular_error(estimacion, real))
print("Gradiente calculado: ", calcular_gradiente(estimacion, real))

for paso in range(1, 4):
    gradiente = calcular_gradiente(estimacion, real)
    estimacion = estimacion - (tasa * gradiente)
    error = calcular_error(estimacion, real)
    print(f"Paso No. {paso}\n gradiente utilizado: {gradiente:.4f}, estimación nueva: {estimacion:.4f}, error nuevo: {error:.4f}")

for indice, pareja in enumerate(parejas, start= 1):
    estimacion = pareja[0]
    real = pareja[1]
    error = calcular_error(estimacion, real)
    gradiente = calcular_gradiente(estimacion, real)
    print("Pareja No.", indice)
    print("Error: ", error)
    print("Gradiente: ", gradiente)
