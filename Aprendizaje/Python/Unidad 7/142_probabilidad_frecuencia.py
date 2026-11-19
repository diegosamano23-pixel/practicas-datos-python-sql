import numpy as np

def resumir_evento(mascara):
    total = len(mascara)
    ocurrencias = mascara.sum()
    return {"total": total, "ocurrencias": ocurrencias, "frecuencia_relativa": ocurrencias/total}


rng = np.random.default_rng(123)
tamaños = [30, 300, 30000]
for n in tamaños:
    tiradas = rng.integers(1, 7, size=n)
    mascara_5_6 = tiradas >= 5
    mascara_par = tiradas % 2 == 0
    resultado_5_6 = resumir_evento(mascara_5_6)
    resultado_par = resumir_evento(mascara_par)
    if n == 30:
        print(tiradas)
    print("-------------EVENTO: MAYOR O IGUAL QUE 5 --------------")
    print("Total de tiradas: ", resultado_5_6['total'])
    print("Número de ocurrencias", resultado_5_6['ocurrencias'])
    print(f"Frecuencia relativa: {resultado_5_6['frecuencia_relativa']:.4f}")
    probabilidad_teorica = 2 / 6
    diferencia = resultado_5_6['frecuencia_relativa'] - 2 / 6
    print(f"Probabilidad teórica: {probabilidad_teorica:.4f}")
    print(f"Diferencia: {diferencia:.4f}")
    print("-------------EVENTO: NÚMEROS PARES --------------")
    print("Total de tiradas: ", resultado_par['total'])
    print("Número de ocurrencias", resultado_par['ocurrencias'])
    print(f"Frecuencia relativa: {resultado_par['frecuencia_relativa']:.4f}")
    diferencia = resultado_par['frecuencia_relativa'] - 3 / 6
    probabilidad_teorica = 3 / 6
    print(f"Probabilidad teórica: {probabilidad_teorica:.4f}")
    print(f"Diferencia: {diferencia:.4f}")
