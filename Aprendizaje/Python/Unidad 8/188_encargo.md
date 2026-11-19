# Ejercicio 188. Almacenamiento y escritura completa

En el 187 ubicamos los datos brutos y los transformados dentro del pipeline. Una **partición por fecha** agrupa los archivos de un día bajo una ruta como `fecha=2026-11-11`. En este ejercicio, `bruto` conserva el JSON de entrada y `procesado` guarda el resultado aplanado.

Si abres el archivo final en modo `w`, su contenido anterior se borra al abrirlo. Si la escritura falla a mitad, otro paso podría encontrar un archivo parcial. Escribe primero en una ruta temporal y publica el resultado completo con `Path.replace()` después de cerrar el archivo temporal. [Python, os.replace](https://docs.python.org/3.14/library/os.html#os.replace).

## Ejemplo

Guarda esto como `ejemplo_escritura_188.py` en Unidad 8. `pathlib` y `tempfile` vienen con Python.

```python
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
```

- `destino.parent` devuelve la carpeta que contiene el archivo final. `mkdir(parents=True, exist_ok=True)` crea las carpetas necesarias y admite que ya existan.
- `TemporaryDirectory(dir=destino.parent)` crea una carpeta temporal junto al destino, en el mismo sistema de archivos. Al salir normalmente del bloque o por una excepción de Python, se limpia la carpeta temporal.
- `write_text()` escribe y cierra el archivo antes de volver. `temporal.replace(destino)` coloca el archivo completo en la ruta final. El ejemplo imprime `listo`. [Python, TemporaryDirectory](https://docs.python.org/3.14/library/tempfile.html#tempfile.TemporaryDirectory). [Python, Path.replace](https://docs.python.org/3.14/library/pathlib.html#pathlib.Path.replace).

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_escritura_188.py
```

## Tu práctica

1. Crea `188_escritura_completa.py` en Unidad 8. Usa `Path(__file__).resolve().parent` para ubicar la carpeta de trabajo. Prepara estas rutas con una variable `fecha = "2026-11-11"`. Coloca una copia de `182_pedidos.json` en la ruta bruta con el nombre `pedidos.json`.

```text
188_datos/
  bruto/fecha=2026-11-11/pedidos.json
  procesado/fecha=2026-11-11/filas.json
```

2. Carga el archivo bruto con `json.load()` y usa `aplanar_pedidos()` del 182 para obtener las tres filas. Puedes copiar esa función al archivo nuevo. Conserva el JSON bruto.
3. Escribe `guardar_json_completo(destino, datos)`. Reutiliza el patrón del ejemplo. Dentro de la carpeta temporal, abre el archivo con `encoding="utf-8"` y escribe con `json.dump(datos, archivo, ensure_ascii=False, indent=2)`. Pon `.replace(destino)` **después** de salir del `with` del archivo y **dentro** del `with` de la carpeta temporal.
4. Guarda el resultado procesado y vuelve a abrirlo con `json.load()`. Comprueba que coincida con las tres filas que produjo `aplanar_pedidos()`.
5. Simula una escritura fallida con `[{"cantidad": 2}, {"cantidad": {1, 2}}]`. El segundo elemento trae un conjunto y `json.dump()` lanza `TypeError`. Guarda primero `antes = destino.read_bytes()`. Llama a tu función con esos datos, captura `TypeError` fuera de ella y verifica que `destino.read_bytes() == antes`. Así compruebas que el archivo válido anterior se conserva aunque la escritura del temporal haya empezado.

Ejecuta desde PowerShell en Unidad 8. Debes obtener tres filas procesadas y confirmar que el archivo previo se conserva tras la falla simulada.

```powershell
& "..\.venv\Scripts\python.exe" .\188_escritura_completa.py
```

## Preguntas de comprensión

1. Si `json.dump()` falla después de escribir una parte del JSON, ¿qué archivo encontrará el siguiente paso del pipeline y por qué?
2. ¿Para qué sirve conservar los datos brutos separados de los procesados y organizados por fecha?
