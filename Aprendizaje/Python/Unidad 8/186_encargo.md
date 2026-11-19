# Ejercicio 186. Cambio de esquema

Una fuente puede agregar campos, dejar de enviar alguno o cambiar el tipo de un valor. Eso es un **cambio de esquema**. Tu pipeline necesita una política para decidir qué cambios puede aceptar antes de enviar las filas al destino.

## Ejemplo

Guarda el ejemplo como `ejemplo_esquema_186.py` en Unidad 8. Usa Python básico.

```python
def proyectar_contacto(registro):
    campos_destino = ("nombre", "pais")
    extras = [campo for campo in registro if campo not in campos_destino]
    contacto = {
        "nombre": registro["nombre"],
        "pais": registro.get("pais", "sin_pais"),
    }
    return contacto, extras


original = {"nombre": "Ana", "campana": "verano"}
contacto, extras = proyectar_contacto(original)
print(contacto)
print(extras)
print(original)
```

El destino del ejemplo espera `nombre` y `pais`. La lista `extras` registra los campos que llegaron fuera de ese conjunto. `get("pais", "sin_pais")` usa el valor por defecto si falta la clave. La función devuelve la fila para el destino y los campos extra. Imprime `{'nombre': 'Ana', 'pais': 'sin_pais'}`, `['campana']` y el diccionario original.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_esquema_186.py
```

## Tu práctica

1. Crea `186_cambio_esquema.py` con `adaptar_fila(fila)`. Recibe una fila de pedidos y devuelve una tupla con la fila lista para cargar y la lista de nombres de campos extra.
2. Usa el esquema de destino del 183: `origen`, `pedido_id`, `canal`, `producto_id` y `cantidad`. Escribe un comentario o un docstring con esta política.

| Cambio de entrada | Política |
| --- | --- |
| Campo extra, por ejemplo `moneda` | Registra su nombre en `extras`. La fila de destino incluye solo los cinco campos previstos. |
| Falta `canal` | Usa `"sin_canal"`. Si la clave existe, conserva su valor y pásalo al validador. |
| Falta otro campo obligatorio | Rechaza la fila con `CAMPO_AUSENTE`. |
| Cambia el tipo de un campo | Rechaza la fila con `TIPO_INVALIDO`. Conserva las reglas del 184. |

3. Construye un diccionario nuevo con los campos de destino que estén presentes. Agrega el valor por defecto de `canal` si falta. Reutiliza tu `validar_fila()` y `ErrorValidacion` del 184. Si falta un campo obligatorio distinto de `canal`, deja que el validador lo detecte. Conserva el diccionario original.
4. Usa esta fila base y prueba cada cambio por separado.

```python
base = {
    "origen": "api_pedidos",
    "pedido_id": "P101",
    "canal": "web",
    "producto_id": "A1",
    "cantidad": 2,
}
```

| Entrada | Resultado esperado |
| --- | --- |
| Fila base | Fila válida y `extras == []` |
| Fila base con `moneda = "MXN"` | Fila válida con los cinco campos y `extras == ["moneda"]` |
| Fila base sin `canal` | Fila válida con `canal == "sin_canal"` |
| Fila base sin `cantidad` | `CAMPO_AUSENTE` en `cantidad` |
| Fila base con `cantidad = "2"` | `TIPO_INVALIDO` en `cantidad` |

5. Muestra las salidas. En la prueba de `moneda`, comprueba que la fila de entrada todavía conserva `moneda` y que la fila de destino tiene las cinco claves previstas. Puedes capturar `ErrorValidacion` en el bloque principal, como en el 184.

```powershell
& "..\.venv\Scripts\python.exe" .\186_cambio_esquema.py
```

## Preguntas de comprensión

1. ¿Por qué aceptamos una fila con `moneda` extra y rechazamos una fila sin `cantidad`?
2. ¿En qué paso se detecta `cantidad = "2"` y qué código debe quedar?
