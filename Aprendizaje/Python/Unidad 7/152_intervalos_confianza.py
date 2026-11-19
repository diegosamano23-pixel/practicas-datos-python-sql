import numpy as np

rng = np.random.default_rng(123)
tamaño = 16
cantidad = 4000
media_s = 40
desviacion_s = 8
simulacion = rng.normal(loc = media_s, scale=desviacion_s, size=(cantidad, tamaño))
error_estandar = desviacion_s / np.sqrt(tamaño)
error_estandar_margen = error_estandar * 1.96
medias = np.mean(simulacion, axis=1)
limite_inferior = medias - error_estandar_margen
limite_superior = medias + error_estandar_margen

print(f"Primer intervalo: [{limite_inferior[0]:.4f}, {limite_superior[0]:.4f}]")

contiene_media = (limite_inferior <= 40) & (limite_superior >=40)
conteo = np.sum(contiene_media)
porcentaje = conteo / cantidad * 100

print(f"Conteo: {conteo}")
print(f"Porcentaje: {porcentaje:.2f}%")
