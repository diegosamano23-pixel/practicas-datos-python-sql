from pathlib import Path
from tempfile import TemporaryDirectory


def guardar_texto_completo(destino, texto):
    destino.parent.mkdir(parents=True, exist_ok=True)

    with TemporaryDirectory(dir=destino.parent) as carpeta:
        temporal = Path(carpeta) / "salida.tmp"
        temporal.write_text(texto, encoding="utf-8")
        temporal.replace(destino)


with TemporaryDirectory() as carpeta_prueba:
    destino = Path(carpeta_prueba) / "reportes" / "estado.txt"
    guardar_texto_completo(destino, "pendiente")
    guardar_texto_completo(destino, "listo")
    print(destino.read_text(encoding="utf-8"))
