import statistics

envios = [
    {"id": 1, "zona": "Cercana", "referencia": 10, "registrado": 8},
    {"id": 2, "zona": "Cercana", "referencia": 12, "registrado": 10},
    {"id": 3, "zona": "Cercana", "referencia": 14, "registrado": 12},
    {"id": 4, "zona": "Lejana", "referencia": 30, "registrado": 28},
    {"id": 5, "zona": "Lejana", "referencia": 18, "registrado": 16},
    {"id": 6, "zona": "Lejana", "referencia": 22, "registrado": 20},
]

envios_cercanos = [r for r in envios if r['zona'] == "Cercana"]
envios_lejanos = [r for r in envios if r['zona'] == "Lejana"]
def resumir_mediciones(registros, campo):
    valores= []
    registros_id = []
    for registro in registros:
        valores.append(registro[campo])
        registros_id.append(registro['id'])
    return {"n": len(valores), "media": statistics.mean(valores), "registro_id": registros_id}

media_base = resumir_mediciones(envios, "referencia")["media"]

resTotal = resumir_mediciones(envios, "referencia")
resCerca = resumir_mediciones(envios_cercanos, "referencia")
resLejos = resumir_mediciones(envios_lejanos, "referencia")

print("----------------VALORES DE REFERENCIA-------------------")
print("Envios totales")
print("id de los registros: ", resTotal['registro_id'])
print(f"Cantidad de valores: {resTotal['n']}")
print(f"Media de valores de referencia: {resTotal['media']:.2f} minutos")
diferencia = resTotal['media'] - media_base
print(f"Diferencia: {diferencia:.2f} minutos")

print("\nEnvios cercanos")
print("id de los registros: ", resCerca['registro_id'])
print(f"Cantidad de valores: {resCerca['n']}")
print(f"Media de valores de referencia: {resCerca['media']:.2f} minutos")
diferencia = resCerca['media'] - media_base
print(f"Diferencia: {diferencia:.2f} minutos")

print("\nEnvios lejanos")
print("id de los registros: ", resLejos['registro_id'])
print(f"Cantidad de valores: {resLejos['n']}")
print(f"Media de valores de referencia: {resLejos['media']:.2f} minutos")
diferencia = resLejos['media'] - media_base
print(f"Diferencia: {diferencia:.2f} minutos")

resTotal = resumir_mediciones(envios, "registrado")
resCerca = resumir_mediciones(envios_cercanos, "registrado")
resLejos = resumir_mediciones(envios_lejanos, "registrado")
print("\n----------------VALORES REGISTRADOS-------------------")
print("Envios totales")
print("id de los registros: ", resTotal['registro_id'])
print(f"Cantidad de valores: {resTotal['n']}")
print(f"Media de valores registrados: {resTotal['media']:.2f} minutos")
diferencia = resTotal['media'] - media_base
print(f"Diferencia: {diferencia:.2f} minutos")

print("\nEnvios cercanos")
print("id de los registros: ", resCerca['registro_id'])
print(f"Cantidad de valores: {resCerca['n']}")
print(f"Media de valores registrados: {resCerca['media']:.2f} minutos")
diferencia = resCerca['media'] - media_base
print(f"Diferencia: {diferencia:.2f} minutos")

print("\nEnvios lejanos")
print("id de los registros: ", resLejos['registro_id'])
print(f"Cantidad de valores: {resLejos['n']}")
print(f"Media de valores registrados: {resLejos['media']:.2f} minutos")
diferencia = resLejos['media'] - media_base
print(f"Diferencia: {diferencia:.2f} minutos")
