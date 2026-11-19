import numpy as np
from statistics import NormalDist
#Para detectar una reducción
#\(H_0\) es nulo. El promedio real es igual o mayor a 40. Por lo tanto, no hay reducciones.
#\(H_1\) El promedio real es menor a 40, por lo que representa un cambio, en este caso una reducción.
subindices = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
muestra = [34, 42, 37, 39, 41, 36, 44, 35]
desviacion_muestra = 4
nivel_significancia = 0.05

media_muestral = np.mean(muestra)
error_estandar = desviacion_muestra/np.sqrt(len(muestra))
z = (media_muestral - 40) / error_estandar
p_valor = NormalDist().cdf(z)

print(f"Valor de z: {z:.4f}")
print(f"p-valor: {p_valor:.4f}")

if p_valor <= 0.05:
    print("Se rechaza H" + "0".translate(subindices))
else:
    print("La evidencia es insuficiente para rechazar H" + "0".translate(subindices))
