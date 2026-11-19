from time import sleep


def aplicar_espera(intento, esperar=sleep):
    segundos = 2 ** (intento - 1)
    esperar(segundos)


pausas = []
for intento in range(1, 4):
    aplicar_espera(intento, esperar=pausas.append)

print(pausas)
