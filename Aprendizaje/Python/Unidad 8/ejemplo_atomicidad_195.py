def aplicar_cambios(agenda, lote):
    trabajo = agenda.copy()
    for codigo in lote:
        if lote[codigo] < 0:
            raise ValueError("No se aceptan valores negativos")
        trabajo[codigo] = lote[codigo]
    return trabajo


agenda = {"A": 12}
lote = {"B": 8, "C": -2}

try:
    agenda = aplicar_cambios(agenda, lote)
except ValueError as error:
    print("No se aplicó el lote:", error)

print(agenda)
