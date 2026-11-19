import statistics

envios = [
    {"envio_id": 1, "cliente_id": "A", "tiempo": 10},
    {"envio_id": 2, "cliente_id": "A", "tiempo": 12},
    {"envio_id": 3, "cliente_id": "A", "tiempo": 14},
    {"envio_id": 4, "cliente_id": "B", "tiempo": 30},
    {"envio_id": 5, "cliente_id": "C", "tiempo": 18},
    {"envio_id": 6, "cliente_id": "C", "tiempo": 22},
]

def resumir_envios(registros):
    tiempos = []
    clientes = []
    for registro in registros:
        clientes.append(registro['cliente_id'])
        tiempos.append(registro['tiempo'])

    return {"cantidad_envios": len(registros), "clientes_distintos":len(set(clientes)), "media_tiempo": statistics.mean(tiempos)}

muestra_1 = envios[:3]
muestra_2 = envios[3:]

print(muestra_1)
print(muestra_2)

res_pob = resumir_envios(envios)
res_m1 = resumir_envios(muestra_1)
res_m2 = resumir_envios(muestra_2)

print("Resumen de población")
print(envios)
print("Cantidad de envios: ", res_pob['cantidad_envios'])
print("Cantidad de clientes distintos: ", res_pob['clientes_distintos'])
print(f"Media del tiempo: {res_pob['media_tiempo']:.2f} minutos")

print("\nResumen de muestra 1")
print(muestra_1)
print("Cantidad de envios: ", res_m1['cantidad_envios'])
print("Cantidad de clientes distintos: ", res_m1['clientes_distintos'])
print(f"Media del tiempo: {res_m1['media_tiempo']:.2f} minutos")

print("\nResumen de muestra 2")
print(muestra_2)
print("Cantidad de envios: ", res_m2['cantidad_envios'])
print("Cantidad de clientes distintos: ", res_m2['clientes_distintos'])
print(f"Media del tiempo: {res_m2['media_tiempo']:.2f} minutos")
