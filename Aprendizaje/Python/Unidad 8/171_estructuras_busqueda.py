registros = [("P101", 3), ("P102", 5), ("P101", 4), ("P103", 2)]

identificadores = []
por_id = {}

for id, cantidad in registros:
    identificadores.append(id)
    por_id[id] = cantidad

unicos = set(identificadores)

print("Lista de identificadores: \n", identificadores)
print("Lista de identificadores únicos: \n", unicos)
print("Lista de última cantidad registrada por id: \n", por_id)
print("Conteo de registros: ", len(registros))
print("Conteo de IDs únicos: ", len(unicos))
print("P101" in identificadores, "P104" in identificadores)
print("P101" in unicos, "P104" in unicos)
print(por_id.get("P101"), por_id.get("P104"))
