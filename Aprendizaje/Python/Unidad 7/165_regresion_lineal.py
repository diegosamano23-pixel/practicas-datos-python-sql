import numpy as np
from scipy.stats import linregress

distancia = np.array([1, 2, 3, 4, 5, 6, 7, 8])
tiempo = np.array([12, 14, 16, 17, 19, 23, 28, 34])
ajuste = linregress(distancia, tiempo)

estimados = ajuste.intercept + ajuste.slope * distancia
residuos = tiempo - estimados

print(f"Pendiente de {ajuste.slope:.2f} minutos/km")
print(f"Intercepto: {ajuste.intercept:.2f} minutos")

for km, real, estimado, residuo in zip(distancia, tiempo, estimados, residuos):
    print("\nKilómetro No. ", km)
    print(f"Tiempo real: {real} minutos" )
    print(f"Tiempo ajustado: {estimado:.2f} minutos")
    print(f"Residuo: {residuo:.2f} minutos")
