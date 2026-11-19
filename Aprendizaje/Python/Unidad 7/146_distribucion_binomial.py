import numpy as np

productos_por_lote = 20
p_defecto = 0.10
cantidad_lotes = 10000

rng = np.random.default_rng(123)
simulacion = rng.binomial(n = productos_por_lote, p = p_defecto, size = cantidad_lotes)
print("n: ", productos_por_lote)
print("p: ", p_defecto)
print("size: ", cantidad_lotes)
print("Forma del array: ", simulacion.shape)
print("Primeros 10 valores: ", simulacion[:10])

def resumir_lotes(lotes):
    cantidad_lotes = len(lotes)
    media_observada = np.mean(lotes)
    varianza_observada = np.var(lotes, ddof = 0)
    lotes_sin_defectos = np.sum(lotes == 0)
    frecuencia_sin_defectos = lotes_sin_defectos / cantidad_lotes

    return {
        "cantidad_lotes": cantidad_lotes,
        "media_obervada": media_observada,
        "varianza_observada": varianza_observada,
        "lotes_sin_defectos": lotes_sin_defectos,
        "frecuencia_sin_defectos": frecuencia_sin_defectos
    }

esperanza = productos_por_lote * p_defecto
varianza_teorica = productos_por_lote * p_defecto * (1 - p_defecto)
probabilidad_cero = (1-p_defecto) ** productos_por_lote

resumen = resumir_lotes(simulacion)

print(f"Esperanza teórica: {esperanza:.4f}")
print(f"Media observada: {resumen['media_obervada']:.4f} defectuosos por lote")
print(f"Varianza teórica: {varianza_teorica:.4f} defectuosos²")
print(f"Varianza observada: {resumen['varianza_observada']:.4f} defectuosos²")
print(f"Probabilidad teórica P(X = 0): {probabilidad_cero:.4f} proporciones")
print(f"Frecuencia observada sin defectos: {resumen['frecuencia_sin_defectos']:.4f} proporciones")
