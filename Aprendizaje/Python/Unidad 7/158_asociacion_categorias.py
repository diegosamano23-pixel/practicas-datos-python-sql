import numpy as np
from scipy.stats import chi2_contingency
#Relacion entre dos variables
# H₀: El canal de atención y la resolución al primer contacto son independientes (no hay asociación).
# H₁: El canal de atención y la resolución al primer contacto no son independientes (sí hay asociación).

observados = np.array([[72, 48], [48, 52], [30, 50]])
nivel_significancia = 0.05
resultado = chi2_contingency(observados)
print("Resultados observados: \n", observados)
print("Resultados esperados: \n", resultado.expected_freq)
print("Resultado estadistico: ", resultado.statistic)
print("Grados de libertad: ", resultado.dof)
print("p - valor: ", resultado.pvalue)

mascara = resultado.expected_freq >= 5
print("¿Cada conteo esperado es de al menos 5? ",mascara.all())
if mascara.all() == True:
    if resultado.pvalue > 0.05:
        print("No se rechaza la hiótesis H₀ debido a que no hay suficiente evidencia estadística para afirmar que las variables están asociadas")
    else:
        print("Se rechaza la hiótesis H₀, ya que hay evidencia que demuestra que las variables están asociadas")

else:
    print("La aproximación requiere revisión")
