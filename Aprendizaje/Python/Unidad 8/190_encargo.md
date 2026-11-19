# Ejercicio 190. Idempotencia de una carga

En el 185 aplicaste una transformación a su propia salida. Ahora vas a ejecutar una carga varias veces sobre un destino. Una **carga idempotente** deja el mismo estado final cuando se repite con la misma entrada. En el 189 cada intento tenía su propio ID. Aquí el destino conserva una sola copia de las filas de un archivo con la misma huella.

En esta práctica, el estado se guarda en un archivo JSON que contiene las filas y las huellas de las cargas completadas. Se escriben juntas con el patrón del 188. Así un fallo antes de publicar el archivo conserva la versión anterior.

## Ejemplo

Guarda esto como `ejemplo_idempotencia_190.py` en Unidad 8. Usa Python básico.

```python
def agregar_codigo(codigos, codigo):
    if codigo in codigos:
        return False
    codigos.append(codigo)
    return True


codigos = []
print(agregar_codigo(codigos, "A1"))
print(agregar_codigo(codigos, "A1"))
print(codigos)
```

La primera llamada agrega `A1` y devuelve `True`. La segunda encuentra el código y devuelve `False`. El estado final queda como `["A1"]`.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_idempotencia_190.py
```

## Tu práctica

1. Crea `190_carga_idempotente.py` con `cargar_pedidos(archivo, ruta_estado)`. Recibe dos objetos `Path`. Lee el archivo de entrada una vez con `archivo.read_bytes()` y calcula su huella con `sha256(contenido).hexdigest()`. `hashlib`, `json`, `pathlib` y `tempfile` vienen con Python.
2. Si ya existe el archivo de estado, léelo con `json.load()`. Si falta, inicia con `{"huellas_procesadas": [], "filas": []}`. Si la huella ya está en `huellas_procesadas`, devuelve `False` y deja el estado sin cambios.
3. Para una huella nueva, usa `json.loads(contenido)` para interpretar los mismos bytes que usaste para la huella. `loads()` recibe los datos directamente, mientras que `load()` recibe un archivo abierto. Reutiliza `aplanar_pedidos()` del 182. Cuando obtengas las filas, agrégalas al estado con `.extend()` para añadirlas una a una a la lista. Añade también la huella y guarda el estado completo con `guardar_json_completo()` del 188. Devuelve `True` después de que se guarde.
4. En una carpeta temporal, prueba con una copia del JSON bruto del 188 y el mismo archivo de estado para los siguientes casos. Si copias el código de las funciones previas, basta con copiar `aplanar_pedidos()` y `guardar_json_completo()`.

| Caso | Resultado esperado |
| --- | --- |
| Primera carga del JSON | `True`, tres filas y una huella |
| Segunda carga del mismo archivo | `False`, el estado conserva los mismos bytes |
| Carga de una copia con otro nombre y los mismos bytes | `False`, el estado conserva los mismos bytes |
| Carga de un archivo con `b'{"pedidos":'` | `JSONDecodeError`, el estado conserva los mismos bytes |

5. Guarda `antes = ruta_estado.read_bytes()` justo después de la primera carga. Comprueba el contenido del estado y compara los bytes después de cada caso posterior. Captura `JSONDecodeError` en la prueba del archivo inválido para comprobar que no se registró su huella.

```powershell
& "..\.venv\Scripts\python.exe" .\190_carga_idempotente.py
```

## Preguntas de comprensión

1. ¿Por qué guardamos la huella de una carga completada junto con las filas en el mismo archivo de estado?
2. Si el JSON falla antes de aplanar, ¿qué pasaría en un reintento si ya hubieras guardado su huella?
