def validar_minutos(minutos):
    if type(minutos) is not int:
        raise ValueError("minutos debe ser un entero")
    if minutos < 0:
        raise ValueError("minutos debe ser mayor o igual a cero")
    return minutos


for valor in (0, "15", True, -1):
    try:
        print(f"{valor!r} aceptado:", validar_minutos(valor))
    except ValueError as error:
        print(f"{valor!r} rechazado:", error)
