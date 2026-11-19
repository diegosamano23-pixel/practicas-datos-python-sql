import numpy as np

rng = np.random.default_rng(123)
tamaños = [1, 5, 30]

for n in tamaños:
    print(f"\n--- TAMAÑO DE MUESTRA (n = {n}) ---")
    matriz = rng.integers(1, 7, size=(4000, n))
    medias = np.mean(matriz, axis=1)
    print("\nForma de la matriz: ", matriz.shape)
    print("Forma del array de medias: ", medias.shape)
    print(f"Promedio de medias: {np.mean(medias):.4f}")
    print(f"Desviación estándar: {np.std(medias, ddof=0):.4f}")
    conteo, bordes = np.histogram(medias, bins = 11, range = (0.75, 6.25))
    print("Conteos: ", conteo)
    print("Bordes: ", bordes)
