

def obtener_ids(filas):
    ids = set()
    for fila in filas:
        ids.add(fila["venta_id"])
    return ids

def sumar_importes(filas):
    acumulador = 0
    for fila in filas:
        acumulador += fila["importe"]
    return acumulador

if __name__ == "__main__":
    origen = [
        {"venta_id": "V901", "importe": 120.0},
        {"venta_id": "V902", "importe": 50.0},
        {"venta_id": "V903", "importe": 80.0},
        {"venta_id": "V904", "importe": 30.0},
    ]

    aceptados = [
        {"venta_id": "V901", "importe": 120.0},
        {"venta_id": "V903", "importe": 80.0},
    ]

    rechazados = [
        {"venta_id": "V902", "importe": 50.0, "motivo": "falta producto_id"},
        {"venta_id": "V904", "importe": 30.0, "motivo": "fecha inválida"},
    ]

    ids_origen = obtener_ids(origen)
    ids_aceptados = obtener_ids(aceptados)
    ids_rechazados = obtener_ids(rechazados)

    suma_origen = sumar_importes(origen)
    suma_aceptados = sumar_importes(aceptados)
    suma_rechazados = sumar_importes(rechazados)

    print(f"Conteo origen: {len(origen)} | Conteo aceptados: {len(aceptados)} | Conteo rechazados: {len(rechazados)}")
    print(f"Suma origen: {suma_origen} | Suma aceptados: {suma_aceptados} | Suma rechazados: {suma_rechazados}")

    conteo_ok = len(origen) == len(aceptados) + len(rechazados)
    ids_ok = (ids_origen == ids_aceptados | ids_rechazados)
    disjuntos_ok = ids_aceptados.isdisjoint(ids_rechazados)
    suma_ok = suma_origen == suma_aceptados + suma_rechazados

    if conteo_ok is False:
        print("Los conteos no coinciden")
    if ids_ok is False:
        print("Los ids de origen no coinciden con los ids de acpetados y rechazados")
    if disjuntos_ok is False:
        print("Aceptados y rechazados no son disjuntos")
    if (suma_ok) is False:
        print("No coincide la suma de importes de origen con la de aceptados y rechazados")

    print("Variable de control de longitudes: ", conteo_ok)
    print("Variable de control de ids: ", ids_ok)
    print("Variable de control de disjuntos: ", disjuntos_ok)
    print("Variable de control de sumas de importes: ", suma_ok)
