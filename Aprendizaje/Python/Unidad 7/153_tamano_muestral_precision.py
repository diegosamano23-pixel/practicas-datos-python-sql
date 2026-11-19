import numpy as np

media_poblacional = 42
escenarios = [{'escenario': "A", 'tamaño_muestras': 16, 'desviacion_poblacional': 8},
              {'escenario': "B", 'tamaño_muestras': 64, 'desviacion_poblacional': 8},
              {'escenario': "C", 'tamaño_muestras': 64, 'desviacion_poblacional': 16}]

def calculos(media_muestral, desviacion_poblacional, tamaño):
    error_estandar = desviacion_poblacional / np.sqrt(tamaño)
    error_estandar_margen = error_estandar * 1.96
    limite_inferior = media_muestral - error_estandar_margen
    limite_superior = media_muestral + error_estandar_margen

    return error_estandar, limite_inferior, limite_superior

rng = np.random.default_rng(123)
for escenario in escenarios:
    print(f"\nEscenario: {escenario['escenario']}")
    error_entandar, limite_inferior, limite_superior = calculos(media_poblacional, escenario['desviacion_poblacional'], escenario['tamaño_muestras'])
    print(f"Error estándar: {error_entandar:.4f}")
    print(f"Intervalo: {limite_inferior:.4f} - {limite_superior:.4f}")
    print(f"Ancho: {limite_superior-limite_inferior:.4f}")
