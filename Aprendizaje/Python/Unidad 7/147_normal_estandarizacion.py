import numpy as np

rng = np.random.default_rng(123)
n = 10000
desviacion = 2
media = 20
simulacion = rng.normal(loc = media, scale = desviacion, size= n)

print("Cantidad de temperaturas: ", n)
print("Media: ", media, "°C")
print("Desviacion: ", desviacion, "°C")
print(simulacion[:10])
media_observada = np.mean(simulacion)
desviacion_observada = np.std(simulacion, ddof=0)
print(f"Media observada de la simulación: {media_observada:.4f} °C")
print(f"Desviacion observada de la simulación: {desviacion_observada:.4f} °C")

def calcular_z(valores, media, desviacion):
    if desviacion == 0:
        return None
    return (valores - media) / desviacion

datos = np.array([16, 20, 24])
datos_z = calcular_z(datos, media, desviacion)
for i, dato in enumerate(datos):
    print(f"Temperatura: {dato} °C --> z = {datos_z[i]:.4f}")

desviacion = 0
datos_z = calcular_z(datos, media, desviacion)
if datos_z is None:
    print("No calculable")

desviacion = 2
simulacion_z = calcular_z(simulacion, media, desviacion)
media_z = np.mean(simulacion_z)
desviacion_z = np.std(simulacion_z, ddof=0)

print(f"Media observada de z: {media_z:.4f}")
print(f"Desviacion observada de z: {desviacion_z:.4f}")

frecuencia_1 = np.sum(np.abs(simulacion_z) <= 1) / len(simulacion_z)
frecuencia_2 = np.sum(np.abs(simulacion_z) <= 2) / len(simulacion_z)

print(f"Frecuencia observada (|z| <= 1): {frecuencia_1:.4f} | Teórica: 0.6827")
print(f"Frecuencia observada (|z| <= 2): {frecuencia_2:.4f} | Teórica: 0.9545")
