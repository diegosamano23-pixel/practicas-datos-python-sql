import csv
import json
from pathlib import Path

base_dir = Path(__file__).resolve().parent
ruta_filas = base_dir / "datos" / "procesado"
rutas = sorted(Path(ruta_filas).glob("fecha=*/filas.json"))

resumen = {}
for ruta in rutas:
    filas = json.loads(ruta.read_text(encoding="utf-8"))
    fecha_lote = ruta.parent.name.split("=")[1]
    print(f"El lote {fecha_lote} tiene {len(filas)} filas")

    for fila in filas:
        clave = (fecha_lote, fila["origen"])
        if clave not in resumen:
            resumen[clave] = {"filas": 0, "unidades": 0}

        resumen[clave]["filas"] += 1
        resumen[clave]["unidades"] += int(fila["cantidad"])

filas_csv = [
    {
        "fecha": fecha,
        "origen": origen,
        "filas": datos["filas"],
        "unidades": datos["unidades"]
    }
    for (fecha, origen), datos in resumen.items()
]

salida = base_dir / ".." / "ventas_analiticas" / "seeds" / "p6_control_fuente.csv"
with salida.open("w", encoding="utf-8", newline="") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=["fecha", "origen", "filas", "unidades"])
    escritor.writeheader()
    escritor.writerows(filas_csv)