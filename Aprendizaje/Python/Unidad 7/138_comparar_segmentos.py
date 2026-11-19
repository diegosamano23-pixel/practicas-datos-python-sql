import numpy as np
import statistics

grupos = [
    {"empresa": "A", "zona": "Cercana",
     "tiempos": [10, 12, 14, 10, 12, 14]},

    {"empresa": "A", "zona": "Lejana",
     "tiempos": [28, 32]},

    {"empresa": "B", "zona": "Cercana",
     "tiempos": [6, 10]},

    {"empresa": "B", "zona": "Lejana",
     "tiempos": [26, 28, 30, 26, 28, 30]},
]

def resumir_grupo(tiempos):
    n = len(tiempos)
    media = statistics.mean(tiempos)
    mediana = statistics.median(tiempos)
    desviacion_estandar = statistics.pstdev(tiempos)
    return {"n": n, "media": media, "mediana": mediana, "desviacion_estandar": desviacion_estandar}



for grupo in grupos:
    tiempos = grupo["tiempos"]
    res = resumir_grupo(tiempos)
    print(f"Empresa: {grupo['empresa']}, Zona: {grupo['zona']}")
    print("Cantidad de pedidos (n): ", res['n'])
    print(f"Media: {res['media']:.2f} minutos")
    print(f"Mediana: {res['mediana']:.2f} minutos")
    print(f"Desviación estándar: {res['desviacion_estandar']:.2f} minutos")

empresas = {}

for grupo in grupos:
    empresa = grupo["empresa"]

    if empresa not in empresas:
        empresas[empresa] = {
            "total_envios": 0,
            "suma_ponderada": 0,
            "cercana": 0,
            "lejana": 0,
            "media_cercana":0,
            "media_lejana":0
        }

    resumen = resumir_grupo(grupo["tiempos"])

    empresas[empresa]["total_envios"] += resumen["n"]
    empresas[empresa]["suma_ponderada"] += resumen["media"] * resumen["n"]

    if grupo["zona"] == "Cercana":
        empresas[empresa]["cercana"] += resumen["n"]
        empresas[empresa]["media_cercana"] += resumen["media"]
    else:
        empresas[empresa]["lejana"] += resumen["n"]
        empresas[empresa]["media_lejana"] += resumen["media"]

for empresa, datos in empresas.items():
    media_global = datos["suma_ponderada"] / datos["total_envios"]

    comparacion_5050 = (datos["media_cercana"] + datos["media_lejana"])/2

    print(f"\nEmpresa {empresa}")
    print(f"Media global: {media_global:.2f}")
    print(f"Total envíos: {datos['total_envios']}")
    print(f"Cercana: {datos['cercana']}")
    print(f"Media cercana: {datos['media_cercana']:.2f} minutos")
    print(f"Lejana: {datos['lejana']}")
    print(f"Media lejana: {datos['media_lejana']:.2f} minutos")
    print(f"Comparación 50/50: {comparacion_5050:.2f} minutos")

# Referencia de cálculo añadida por el docente a petición de Diego.
# Empresa A: cercana = (10 + 12 + 14 + 10 + 12 + 14) / 6 = 12 min.
# Empresa A: lejana = (28 + 32) / 2 = 30 min.
# Número total de envíos de A = 6 + 2 = 8.
# Suma ponderada de A = 12 * 6 + 30 * 2 = 132 min acumulados.
# Media global observada de A = 132 / 8 = 16.50 min.
# Comparación 50/50 de A = 0.5 * 12 + 0.5 * 30 = 21.00 min.
# Esta comprobación es apoyo docente; la interpretación la explica Diego.
