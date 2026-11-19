# Ejercicio 189. Identidad de una carga

En el 174 generaste un identificador para cada ejecución. En el 188 guardaste los archivos brutos y los procesados. Ahora vas a registrar dos datos distintos sobre cada intento de carga.

- La **huella SHA-256** se calcula a partir de los bytes del archivo. Una copia con los mismos bytes conserva la huella aunque cambie de nombre.
- El **identificador de ejecución** distingue cada intento. Puedes generarlo con `uuid4()` y usar `str()` para guardarlo como texto en JSON.

[Python, hashlib](https://docs.python.org/3.14/library/hashlib.html). [Python, uuid4](https://docs.python.org/3.14/library/uuid.html#uuid.uuid4).

## Ejemplo

Guarda esto como `ejemplo_identidad_189.py` en Unidad 8. Ambos módulos vienen con Python.

```python
from hashlib import sha256
from uuid import uuid4


datos = b"total=12"
huella = sha256(datos).hexdigest()
print(len(huella))
print(huella == sha256(b"total=12").hexdigest())
print(huella == sha256(b"total=13").hexdigest())
print(str(uuid4()) != str(uuid4()))
```

La `b` indica bytes. `sha256(datos).hexdigest()` devuelve la huella como una cadena de 64 caracteres hexadecimales. El ejemplo imprime `64`, `True`, `False` y `True`.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_identidad_189.py
```

## Tu práctica

1. Crea `189_identidad_carga.py` con `registrar_carga(archivo, ruta_historial)`. Ambas entradas son objetos `Path`. Usa `archivo.read_bytes()` para obtener los bytes y calcula la huella SHA-256.
2. Carga el historial con `json.load()` si el archivo existe. Si todavía falta, empieza con `[]`. Usa `any(registro["huella"] == huella for registro in historial)` para saber si algún intento previo tenía la misma huella. `any()` devuelve `True` en cuanto encuentra una coincidencia y devuelve `False` si el historial está vacío.
3. Crea un registro con `archivo` (usa `archivo.name`), `huella`, `ejecucion_id` y `repetido`. Genera el ID una vez por llamada. Agrega el registro al historial incluso si está repetido. Reutiliza `guardar_json_completo()` del 188 para escribir el historial y devuelve el registro nuevo.
4. Usa una carpeta de prueba y el mismo `historial.json` para los tres intentos. Puedes crear archivos de prueba con `Path.write_bytes()`.

| Intento | Archivo y contenido | repetido |
| --- | --- | --- |
| 1 | `pedidos.json` con `b'{"cantidad": 2}'` | `False` |
| 2 | `copia.json` con los mismos bytes | `True` |
| 3 | `pedidos.json` actualizado a `b'{"cantidad": 3}'` | `False` |

5. Vuelve a abrir el historial y comprueba que contiene los tres registros en ese orden. Los dos primeros deben tener la misma huella. El tercero debe tener una distinta. Los tres IDs de ejecución deben ser distintos.

```powershell
& "..\.venv\Scripts\python.exe" .\189_identidad_carga.py
```

## Preguntas de comprensión

1. ¿Por qué el segundo archivo se marca como repetido aunque tenga otro nombre?
2. ¿Para qué sirve guardar un ID nuevo en el segundo intento si su huella ya estaba registrada?
