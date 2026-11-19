def agregar_codigo(codigos, codigo):
    if codigo in codigos:
        return False

    codigos.append(codigo)
    return True


codigos = []
print(agregar_codigo(codigos, "A1"))
print(agregar_codigo(codigos, "A1"))
print(codigos)
