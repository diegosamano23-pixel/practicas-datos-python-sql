from pathlib import Path

def leer_pedidos():
    raiz = Path(__file__).resolve().parent.parent
    entrada = raiz / "data" / "pedidos.txt"
    texto = entrada.read_text(encoding='utf-8')
    return texto.splitlines()

if __name__ == "__main__":
    print(leer_pedidos())
