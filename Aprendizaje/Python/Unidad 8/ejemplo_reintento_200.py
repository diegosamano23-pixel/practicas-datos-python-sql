def leer_muestra(fallar=False):
    if fallar:
        raise OSError("Falla temporal simulada")
    return ["fila válida"]


try:
    resultado = leer_muestra(fallar=True)
except OSError as error:
    print("Falló el primer intento:", error)
    resultado = leer_muestra()

print(resultado)
