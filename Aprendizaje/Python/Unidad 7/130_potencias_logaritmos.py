import math

periodos = [0, 1, 2, 3]
valores = [1, 10, 10000, 0, -10]

def calcular_crecimiento_compuesto(inicial, tasa, periodos):
    return inicial * (1 + tasa) ** periodos

tasa = 0.10
inicial = 1000

for periodo in periodos:
    valor_final = calcular_crecimiento_compuesto(inicial, tasa, periodo)
    print(f"Periodo: {periodo}, Valor final: {valor_final:.2f} MXN")

def calcular_log10(valor):
    if valor <= 0:
        return None
    return math.log10(valor)

for valor in valores:
    logaritmo = calcular_log10(valor)
    if logaritmo is not None:
        print(f"El logaritmo base 10 de {valor} es {logaritmo:.2f}")
        print(f"10 elevado a {logaritmo:.2f} es {10 ** logaritmo:.2f}")
    else:
        print(f"No se puede calcular el logaritmo base 10 de {valor} porque es menor o igual a cero.")
