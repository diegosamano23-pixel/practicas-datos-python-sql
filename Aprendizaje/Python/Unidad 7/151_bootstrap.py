import numpy as np

tiempos = np.array([31, 35, 36, 39, 42, 44, 48, 53])
media_original = np.mean(tiempos)

print("La media original es: ", media_original, " minutos")

rng = np.random.default_rng(123)
remuestras = rng.choice(tiempos, size=(5000, len(tiempos)), replace = True)
print("La forma de la matriz de remuestras es de: ", remuestras.shape)
print("Primera fila de la matriz: ", remuestras[:1])

medias = []
for muestra in remuestras:
    medias.append(np.mean(muestra))

for i in range(3):
    print(f"Media No. {i+1}: {medias[i]:.4f}")

error_estandar = np.std(medias, ddof=1)
desviacion_tiempos = np.std(tiempos, ddof=1)
raiz = np.sqrt(len(tiempos))
print(f"Error estándar de bootstrap {error_estandar:.4f} minutos")
print(f"{desviacion_tiempos:.4f}/{raiz:.4f} = {desviacion_tiempos/raiz:.4f} minutos")
print(f"Diferencia: {abs(desviacion_tiempos/raiz - error_estandar):.4f} minutos")
