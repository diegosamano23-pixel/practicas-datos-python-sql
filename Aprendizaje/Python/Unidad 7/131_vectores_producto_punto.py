import numpy as np

envios = [
    {"envio": "A", "distancia_km": 3, "paquetes": 4},
    {"envio": "B", "distancia_km": 6, "paquetes": 2},
    {"envio": "C", "distancia_km": 0, "paquetes": 0},
]

def estimar_tiempo(datos, coeficientes, base):
    if datos is None or coeficientes is None or base is None:
        return None
    return np.dot(datos, coeficientes) + base

for envio in envios:
    datos = np.array([envio["distancia_km"], envio["paquetes"]])
    coeficientes = np.array([2, 0.5])
    base = 5
    tiempo_estimado = estimar_tiempo(datos, coeficientes, base)
    print(f"Envío: {envio['envio']} con una distancia de {envio['distancia_km']} km y {envio['paquetes']} paquetes. Estimación ilustrativa: {tiempo_estimado} minutos")
    if envio['envio'] == 'A':
        print(np.shape(datos))
        print(datos * coeficientes)
        print(tiempo_estimado - base, " minutos")
