# Ejercicio 181. Autenticación y pruebas de API

En el 173 cargaste el token desde una variable de entorno. Ahora vas a usarlo en una petición simulada. Un **encabezado HTTP** es un dato adicional que viaja con la petición. Una API que usa tokens Bearer espera el token en el encabezado `Authorization` con el formato `Bearer TOKEN`. Usa únicamente un token ficticio durante la práctica. [RFC 6750, encabezado Authorization](https://www.rfc-editor.org/rfc/rfc6750.html#section-2.1).

## Ejemplo

Guarda esto como `test_ejemplo_api_181.py` en Unidad 8. `json`, `os`, `urllib.request` e `io` vienen con Python. Usa el pytest que instalaste en el 175.

```python
import json
import os
import urllib.request
from io import BytesIO


def leer_estado():
    formato = os.getenv("DEMO_FORMATO", "application/json")
    peticion = urllib.request.Request(
        "https://ejemplo.invalid/estado",
        headers={"Accept": formato},
    )
    with urllib.request.urlopen(peticion, timeout=3) as respuesta:
        return json.load(respuesta)


def test_estado(monkeypatch):
    def abrir_simulado(peticion, timeout):
        assert peticion.get_header("Accept") == "application/vnd.demo+json"
        assert timeout == 3
        return BytesIO(b'{"estado": "activo"}')

    monkeypatch.setenv("DEMO_FORMATO", "application/vnd.demo+json")
    monkeypatch.setattr(urllib.request, "urlopen", abrir_simulado)
    assert leer_estado() == {"estado": "activo"}
```

- `Request(url, headers={...})` prepara la petición. `urlopen(peticion, timeout=3)` sería la llamada que la envía.
- `monkeypatch` es una fixture de pytest, como `tmp_path` en el 176. `setenv(nombre, valor)` configura una variable durante la prueba. `setattr(objeto, nombre, reemplazo)` cambia temporalmente una función. Aquí pytest hace que `urllib.request.urlopen` llame a `abrir_simulado` y luego restaura la función original.
- `BytesIO(b'...')` crea una respuesta de bytes en memoria que se puede leer con `json.load()`. `get_header()` permite inspeccionar un encabezado de la petición simulada. [Documentación de monkeypatch](https://docs.pytest.org/en/stable/how-to/monkeypatch.html). [Documentación de urllib.request](https://docs.python.org/3.14/library/urllib.request.html).

Desde PowerShell, en Unidad 8, ejecuta el ejemplo. Debe mostrar `1 passed` sin conectarse a internet.

```powershell
& "..\.venv\Scripts\python.exe" -m pytest -q .\test_ejemplo_api_181.py
```

## Tu práctica

1. Crea `cliente_api_181.py` con `consultar_pedidos(url)`. Lee `PEDIDOS_TOKEN` con `os.getenv()`. Si falta, está vacío o tiene solo espacios, lanza `ValueError` con un mensaje que nombre la variable, antes de abrir la petición.
2. Usa `Request` para preparar una petición con el encabezado `Authorization`. El valor se construye con `f"Bearer {token}"`. Llama a `urllib.request.urlopen(peticion, timeout=5)` y devuelve el resultado de `json.load()`. Mantén el token fuera de los mensajes y de la salida. Deja que `HTTPError` se propague para que quien llame a la función pueda consultar su código.
3. En `test_cliente_api_181.py`, escribe estas tres pruebas con `monkeypatch`. Usa `"https://ejemplo.invalid/pedidos"` en todas.

   - **Token configurado.** Usa `setenv("PEDIDOS_TOKEN", "token_de_prueba")`. La función simulada comprueba `peticion.get_header("Authorization") == "Bearer token_de_prueba"` y `timeout == 5`. Devuelve `BytesIO(b'{"pedidos": [101]}')`. La prueba comprueba que el cliente devuelve `{"pedidos": [101]}`.
   - **Token ausente.** Usa `delenv("PEDIDOS_TOKEN", raising=False)` para quitar la variable aunque ya estuviera ausente. Tu reemplazo de `urlopen` debe fallar con `AssertionError` si se llama. Usa `pytest.raises(ValueError)` para comprobar que se detecta la falta antes de abrir la petición.
   - **HTTP 401.** Configura el token ficticio y simula el error con `HTTPError(peticion.full_url, 401, "Unauthorized", None, None)`. Usa `with pytest.raises(HTTPError) as error:` y después comprueba `error.value.code == 401`. `error.value` es la excepción capturada.

Ejecuta desde Unidad 8. Debe mostrar `3 passed`.

```powershell
& "..\.venv\Scripts\python.exe" -m pytest -q .\test_cliente_api_181.py
```

## Preguntas de comprensión

1. ¿Qué verifica la prueba del encabezado `Authorization` y por qué usa un token ficticio?
2. ¿Qué sustituye `monkeypatch.setattr` en la prueba y qué pasaría al probar la función sin esa sustitución?
