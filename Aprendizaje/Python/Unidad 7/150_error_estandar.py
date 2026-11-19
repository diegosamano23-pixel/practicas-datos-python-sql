import numpy as np

rng = np.random.default_rng(123)
tamaños = [4, 16, 64]

for n in tamaños:
    print(f"\n--- TAMAÑO DE MUESTRA (n = {n}) ---")
    simulacion = rng.normal(loc = 40, scale = 8, size=(4000, n))
    print(f"Media: {np.mean(simulacion):.4f} minutos")

    medias = np.mean(simulacion, axis = 1)
    desviacion_individual = np.std(simulacion, ddof=0)
    desviacion_medias = np.std(medias, ddof=0)
    error_estandar_teorico = 8 / np.sqrt(n)

    print(
      "Desviación de los tiempos individuales:"
      f" {desviacion_individual:.4f} minutos"
    )
    print(f"Desviación de las 4000 medias: {desviacion_medias:.4f} minutos")
    print(f"Error estándar teórico: {error_estandar_teorico:.4f} minutos")

    s = np.std(simulacion[0], ddof=1)
    error_estandar_estimado = s / np.sqrt(n)
    print(f"Desviación muestral s (primer lote): {s:.4f} minutos")
    print(f"Error estándar estimado: {error_estandar_estimado:.4f} minutos")
