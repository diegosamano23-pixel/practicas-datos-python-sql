# Ejercicio 180. Reintentos y espera progresiva

En el 178 separaste el estado HTTP de los errores de datos. Ahora vas a decidir cuándo volver a intentar una petición de lectura. Un **fallo transitorio** puede desaparecer por sí solo. HTTP 503 indica que el servidor está temporalmente indisponible. HTTP 400 indica un problema con la petición. Para esta práctica, reintenta solo el 503. [HTTP 503 en RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.4). [HTTP 400 en RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.1).

La **espera progresiva** aumenta la pausa entre reintentos. En este ejercicio la pausa se duplica después de cada fallo reintentable. Con un máximo de tres intentos, hay hasta dos pausas, de uno y dos segundos.

## Ejemplo

Guarda este código como `ejemplo_espera_180.py` en Unidad 8. `time` viene con Python.

```python
from time import sleep


def aplicar_espera(intento, esperar=sleep):
    segundos = 2 ** (intento - 1)
    esperar(segundos)


pausas = []
for intento in range(1, 4):
    aplicar_espera(intento, esperar=pausas.append)

print(pausas)
```

`**` eleva a una potencia. `2 ** (intento - 1)` genera `1`, `2` y `4` para los intentos `1`, `2` y `3`. `sleep(segundos)` realiza la pausa. Al pasar `pausas.append` sin paréntesis, le das a la función otra manera de aplicar la espera. Guarda los segundos en la lista y permite verificar la secuencia sin esperar de verdad. Debe imprimir `[1, 2, 4]`. [Documentación de time.sleep](https://docs.python.org/3.14/library/time.html#time.sleep).

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_espera_180.py
```

## Tu práctica

1. Crea `180_reintentos.py` y copia el simulador. Cada llamada consume un estado del iterador con `next()`. Ante un 200 devuelve un diccionario. Para otros estados lanza `HTTPError`, cuyo `code` puedes revisar como en el 178.

```python
from urllib.error import HTTPError


def solicitar_simulada(estados):
    estado = next(estados)
    if estado == 200:
        return {"pedidos": [101]}
    raise HTTPError("https://ejemplo.invalid/pedidos", estado, "Simulado", None, None)
```

2. Escribe `consultar_con_reintentos(estados, esperar=sleep)`. Limita la función a tres intentos en total. Si `solicitar_simulada(estados)` devuelve datos, regrésalos. Si lanza `HTTPError`, espera y reintenta solo cuando `error.code` sea `503` y quede otro intento. Si el estado es distinto o ya se agotaron los intentos, vuelve a lanzar la excepción con `raise` dentro del `except`.
3. Usa `esperar(segundos)` para aplicar la pausa. Al probar, crea una lista `pausas = []` por caso y llama a tu función con `iter([...])` y `esperar=pausas.append`. En los casos de error, captura `HTTPError` fuera de la función para mostrar el código y las pausas. Usa un iterador nuevo en cada caso.

| Estados simulados | Resultado esperado | Pausas |
| --- | --- | --- |
| `[200]` | Datos en el primer intento | `[]` |
| `[503, 503, 200]` | Datos en el tercer intento | `[1, 2]` |
| `[400, 200]` | HTTP 400 en el primer intento | `[]` |
| `[503, 503, 503, 200]` | HTTP 503 en el tercer intento | `[1, 2]` |

Desde PowerShell, en Unidad 8, ejecuta las comprobaciones. Esta práctica usa respuestas simuladas y no requiere internet ni paquetes adicionales.

```powershell
& "..\.venv\Scripts\python.exe" .\180_reintentos.py
```

## Preguntas de comprensión

1. Si el primer intento devuelve HTTP 400, ¿por qué la función debe terminar aunque la secuencia simulada tenga un 200 después?
2. Con tres intentos permitidos y tres respuestas 503, ¿por qué hay dos pausas?
