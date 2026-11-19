import numpy as np

distribucion = [
    {"valor": 0, "probabilidad": 0.10},
    {"valor": 1, "probabilidad": 0.40},
    {"valor": 2, "probabilidad": 0.30},
    {"valor": 3, "probabilidad": 0.20},
]

def calcular_esperanza(distribucion):
    suma = 0
    for dato in distribucion:
        suma += (dato['valor'] * dato['probabilidad'])
    return suma

esperanza = calcular_esperanza(distribucion)
probabilidades = []
valores = []
sum_prob = 0
for dato in distribucion:
    valores.append(dato['valor'])
    probabilidades.append(dato['probabilidad'])
    sum_prob += dato['probabilidad']
    print("\nValor: ", dato['valor'])
    print("Probabilidad: ", dato['probabilidad'])

print("\nSuma de probabilidades: ", sum_prob)
print(f"Media teórica de incidencias por turno: {esperanza:.4f}\n")

rng = np.random.default_rng(123)
tamaños = [10, 10000]
for n in tamaños:
    simulacion = rng.choice(valores, size = n, p = probabilidades)
    if n == 10:
        print(f"Simulación para un tamaño de {n}: {simulacion}")
    print("Tamaño de simulación: ", n)
    print("Media observada: ", np.mean(simulacion))
    print(f"Diferencia:  {np.mean(simulacion) - esperanza:.4f}\n")
