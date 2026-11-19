ids_origen = {"A1", "B2", "C3"}
ids_aceptados = {"A1", "C3"}
ids_rechazados = {"B2"}

print(ids_origen == ids_aceptados | ids_rechazados)
print(ids_aceptados.isdisjoint(ids_rechazados))
