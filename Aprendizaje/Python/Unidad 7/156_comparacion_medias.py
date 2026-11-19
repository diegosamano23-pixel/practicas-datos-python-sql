import numpy as np
from statistics import NormalDist
from scipy.stats import ttest_ind

#Para detectar cualquier diferencia
#H₀ es nulo. El promedio del método nuevo es igual a metodo actual. Por lo tanto, no hay cambios.
#H₁ El promedio del método nuevo es diferente al del método actual, por lo que representa una diferencia.
# Cada tiempo corresponde a un pedido distinto e independiente, y suponemos que los tiempos de cada método siguen una distribución aproximadamente normal.
m_actual = [19, 22, 23, 25, 24, 20, 21, 26]
m_nuevo = [16, 19, 20, 21, 17, 23, 18]
nivel_significancia = 0.05

tamaño_actual = len(m_actual)
tamaño_nuevo = len(m_nuevo)
media_actual = np.mean(m_actual)
media_nuevo = np.mean(m_nuevo)
diferencia = media_nuevo - media_actual

print(f"Método actual - Tamaño: {tamaño_actual}, Media: {media_actual:.2f}")
print(f"Método nuevo - Tamaño: {tamaño_nuevo}, Media: {media_nuevo:.2f}")
print(f"Diferencia (nuevo - actual): {diferencia:.2f}\n")

resultado = ttest_ind(m_nuevo, m_actual, equal_var=False, alternative = "two-sided")
estadistico = resultado.statistic
p_valor = resultado.pvalue
print(f"Estadístico t: {estadistico:.4f}")
print(f"P-valor: {p_valor:.4f}")

if p_valor < nivel_significancia:
    print("Conclusión: Como el p-valor es menor que 0.05, rechazamos H₀. Hay evidencia estadísticamente significativa de diferencia entre los métodos.")
    print(f"La muestra del método nuevo tardó {diferencia:.2f} minutos a comparación del método actual.")
else:
    print("Conclusión: No hay suficiente evidencia para rechazar H₀.")
    print(f"La muestra del método nuevo tardó {diferencia:.2f} minutos a comparación del método actual.")
