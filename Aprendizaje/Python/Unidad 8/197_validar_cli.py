import argparse
from datetime import date
from pathlib import Path

def leer_argumentos():
    parser = argparse.ArgumentParser(description="Valida parámetros de ruta y fecha")
    parser.add_argument("--archivo", required=True, help="Ruta del archivo")
    parser.add_argument("--fecha-inicio", required=True, help="Fecha de inicio")
    args = parser.parse_args()

    return args

if __name__ == "__main__":
    args = leer_argumentos()
    fecha_inicio = args.fecha_inicio
    archivo = args.archivo
    try:
        fecha = date.fromisoformat(fecha_inicio)
    except ValueError:
        print("Se espera un formato YYYY-MM-DD")
        raise SystemExit(2)

    ruta = Path(archivo)

    if ruta.is_file() is False:
        print("El archivo no se encontró ", ruta)
        raise SystemExit(1)

    print("La validación es válida")
    print("Ruta del archivo: ", ruta)
    print("Fecha de inicio: ", fecha)
    raise SystemExit(0)
