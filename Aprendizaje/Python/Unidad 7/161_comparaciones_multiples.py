
pruebas = [1, 5, 20]
p_valores = {"Norte": 0.004, "Sur": 0.012, "Centro": 0.033, "Este": 0.041, "Oeste": 0.280}
alfa_global = 0.05
for n in pruebas:
    p_falso_pos = 1 - 0.95 ** n
    print(f"Para {n} prueba(s):  {p_falso_pos*100:.2f}%")

alfa_por_prueba = alfa_global / len(p_valores)
print("\n")
i = 0
j = 0
for grupo, p in p_valores.items():
    rechazar = p <= alfa_por_prueba
    print(grupo, p, rechazar)
    if p <= alfa_por_prueba:
        print("Se alcanzó el umbral ajustado")
        i += 1
    if p <= alfa_global:
        j +=1

print("Cantidad de sucursales que pasaron con Bonferroni: ", i)
print("Cantidad de sucursales sin ajuste: ", j)
