import csv
import json
from pathlib import Path

base_dir = Path(__file__).resolve().parent
ruta_filas = base_dir / "datos" / "procesado"
rutas = sorted(Path(ruta_filas).glob("fecha=*/filas.json"))

todas = []
for ruta in rutas:
    filas = json.loads(ruta.read_text(encoding="utf-8"))
    fecha_lote = ruta.parent.name.split("=")[1]
    for fila in filas:
        fila["fecha_lote"] = fecha_lote
    todas.extend(filas)
    print(f"El lote tiene {len(filas)} filas")

salida = base_dir / ".." / "ventas_analiticas" / "seeds" / "p6_pedidos.csv"
with salida.open("w", encoding="utf-8", newline="") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=["origen", "pedido_id", "canal", "producto_id", "cantidad", "fecha_lote"])
    escritor.writeheader()
    escritor.writerows(todas)