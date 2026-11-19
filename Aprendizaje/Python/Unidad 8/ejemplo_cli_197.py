import argparse

parser = argparse.ArgumentParser(description="Muestra el nombre del proceso")
parser.add_argument("--nombre", required=True, help="Nombre del proceso")
args = parser.parse_args()
print(args.nombre)
