
def aplicar_lote(destino, lote):
    for clave in lote:
        destino[clave] = lote[clave]

if __name__ == "__main__":
    destino_inicial = {
        "P301": {"importe": 120.0},
        "P302": {"importe": 80.0},
    }

    lote_nuevo = {
        "P302": {"importe": 95.0},
        "P303": {"importe": 40.0},
    }

    referencia_completa = {
        "P301": {"importe": 120.0},
        "P302": {"importe": 95.0},
        "P303": {"importe": 40.0},
    }

    destino_actualizado = destino_inicial.copy()
    aplicar_lote(destino_actualizado, lote_nuevo)

    print("1. Destino después de la carga:")
    print(destino_actualizado)

    print("2. ¿Coincide exactamente con la referencia completa?")
    print(destino_actualizado == referencia_completa)
