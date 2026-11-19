from transformaciones_175 import normalizar_codigo

def iterar_codigos(ruta):
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            codigo = linea.strip()
            if codigo:
                yield normalizar_codigo(codigo)
