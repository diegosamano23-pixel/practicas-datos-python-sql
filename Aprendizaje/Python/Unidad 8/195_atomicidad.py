
def cargar_atomico(destino, lote):
    trabajo = destino.copy()
    for clave in lote:
        if lote[clave] < 0:
            raise ValueError("No se aceptan cantidades negativas")
        trabajo[clave] = lote[clave]
    return trabajo

if __name__ == "__main__":
    destino = {"P401": 100, "P402": 80}
    lote = {"P402": 95, "P403": 40, "P404": -1}
    destino_antes = destino.copy()

    try:
        destino = cargar_atomico(destino, lote)
    except ValueError as error:
        print("No se aplicó el lote: ", error)

    print("\nDestino después del fallo: ", destino)
    print("¿El destino permanece exactamente igual al original?: ", destino == destino_antes)

    lote = {"P402": 95, "P403": 40, "P404": 1}
    try:
        destino = cargar_atomico(destino, lote)
    except ValueError as error:
        print("Error inesperado: ", error)
    print("Destino final actualizado: ", destino)
