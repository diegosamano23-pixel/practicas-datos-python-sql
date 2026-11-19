from math import sqrt
from statistics import NormalDist

normal = NormalDist()
nivel_significancia = 0.05
potencia_objetivo = 0.80

z_alfa = normal.inv_cdf(1-nivel_significancia)
z_potencia = normal.inv_cdf(potencia_objetivo)

escenarios = [{'escenario': "A", 'tamaño_muestras': 16, 'desviacion_poblacional': 8},
              {'escenario': "B", 'tamaño_muestras': 64, 'desviacion_poblacional': 8},
              {'escenario': "C", 'tamaño_muestras': 64, 'desviacion_poblacional': 16}]

def calc_emd(desviacion, tamaño, z_alfa, z_potencia):
    return desviacion/sqrt(tamaño), (z_alfa + z_potencia) * desviacion/sqrt(tamaño)

for escenario in escenarios:
    print("\nEscenario:", escenario['escenario'])
    desviacion = escenario['desviacion_poblacional']
    tamaño = escenario['tamaño_muestras']
    error_estandar, emd = calc_emd(desviacion, tamaño, z_alfa, z_potencia)
    print(f"Error estandar: {error_estandar:.2f} minutos")
    print(f"Efecto Mínimo Detectable (EMD): {emd:.2f} minutos")
    if emd <= 3:
        print("Cumple con la reducción indicada (3 minutos), con al menos 80% de potencia")
