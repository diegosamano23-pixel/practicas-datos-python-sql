from pathlib import Path

def iterar_pedidos(ruta):
    with open(ruta, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            codigo = linea.strip()
            if codigo:
                yield codigo
carpeta = Path(__file__).resolve().parent
ruta = carpeta / "172_pedidos.txt"

flujo = iterar_pedidos(ruta)
print(next(flujo, None))

for codigo in flujo:
    print(codigo)

print(next(flujo, None))
