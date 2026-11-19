import numpy as np

tiempos = np.array([10, 12, 12, 14, 16, 18, 28, 40])

q1, q2, q3 = np.quantile(tiempos, [0.25, 0.50, 0.75], method = "linear")

# q1 = 12
# q2 = 15
# q3 = 20.5
# IQR = 20.5 - 12 = 8.5
# Limite inf = 12 - (8.5 * 1.5) = -0.75
# Limite sup = 20.5 + (8.5 * 1.5) = 33.25

def resumir_iqr(tiempos, factor):
    q1, q2, q3 = np.quantile(tiempos, [0.25, 0.50, 0.75], method = "linear")
    iqr = q3 - q1
    limInf = q1 - factor*iqr
    limSup = q3 + factor*iqr
    atipicos = []
    for tiempo in tiempos:
        if (tiempo < limInf) | (tiempo > limSup):
            atipicos.append(int(tiempo))
    return {
        "q1": q1,
        "q2": q2,
        "q3": q3,
        "iqr": iqr,
        "limInf": limInf,
        "limSup": limSup,
        "atipicos": atipicos
    }

factor1 = 1.5
factor2 = 3.0

res = resumir_iqr(tiempos, factor1)
print(f"Factor utilizado: {factor1}")
print(f"Q1 = {res['q1']:.2f} minutos")
print(f"Q2 = {res['q2']:.2f} minutos")
print(f"Q3 = {res['q3']:.2f} minutos")
print(f"IQR = {res['iqr']:.2f} minutos")
print(f"Límite inferior = {res['limInf']:.2f} minutos")
print(f"Límite superior = {res['limSup']:.2f} minutos")
print(f"Valores atípicos = {res['atipicos']}")
print(f"Array original (tiempos) = {tiempos}")

factor1 = 3.0
res = resumir_iqr(tiempos, factor1)
print(f"Factor utilizado: {factor1}")
print(f"Q1 = {res['q1']:.2f} minutos")
print(f"Q2 = {res['q2']:.2f} minutos")
print(f"Q3 = {res['q3']:.2f} minutos")
print(f"IQR = {res['iqr']:.2f} minutos")
print(f"Límite inferior = {res['limInf']:.2f} minutos")
print(f"Límite superior = {res['limSup']:.2f} minutos")
print(f"Valores atípicos = {res['atipicos']}")
print(f"Array original (tiempos) = {tiempos}")

#Lo principal que cambia entre ambos criterios es la ampliación de los límites debido al aumento de 1.5 a 3 de los factores. Por lo tanto, entran todos los valores dentro de esos nuevos rangos.
