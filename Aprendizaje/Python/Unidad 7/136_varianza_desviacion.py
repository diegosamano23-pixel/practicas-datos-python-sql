import statistics

lotes = {
    "A": [18, 20, 20, 22],
    "B": [10, 20, 20, 30],
    "C": [20, 20, 20, 20],
}

# Cálculos manuales para A
# Datos: [18, 20, 20, 22]
# Media = (18 + 20 + 20 + 22) / 4 = 80 / 4 = 20 min
# Diferencias respecto a la media: [-2, 0, 0, 2]
# Diferencias al cuadrado: [4, 0, 0, 4]
# Suma de cuadrados = 8
# Varianza poblacional = 8 / 4 = 2.0 min²
# Desviación estándar = sqrt(2.0) ≈ 1.4142 min


def resumir_dispersion(tiempos):
    return {
        "media": statistics.mean(tiempos),
        "varianza": statistics.pvariance(tiempos),
        "desviacion_estandar": statistics.pstdev(tiempos),
    }


for nombre, tiempos in lotes.items():
    datos = resumir_dispersion(tiempos)
    print(f"Lote {nombre}:")
    print(f"media: {datos['media']:.4f} min")
    print(f"varianza: {datos['varianza']:.4f} min²")
    print(f"desviación estándar: {datos['desviacion_estandar']:.4f} min")

# A y B tienen la misma media (20 min), pero A está mucho menos disperso que B.
# Las medias iguales no implican que los tiempos se comporten igual: B tiene valores
# más alejados de la media (10 y 30), por lo que su varianza y desviación estándar son mayores.
# En C, todos los tiempos son iguales, así que cada diferencia respecto a la media es 0,
# las diferencias al cuadrado suman 0 y la desviación estándar es exactamente 0 min.
# Eso es un resultado válido: no hay variabilidad en el lote, solo una repetición constante.
