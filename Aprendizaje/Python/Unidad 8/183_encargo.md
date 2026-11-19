# Ejercicio 183. Esquema y tipos de entrada

En el 182 aplanaste un JSON y comprobaste que sus claves obligatorias estuvieran presentes. Ahora vas a validar cada fila antes de cargarla. El **esquema** indica qué campos requiere el pipeline y qué tipo debe tener cada uno. Una **regla de negocio** dice qué valores acepta para este proceso. Por ejemplo, cero es un entero y un detalle de venta de esta práctica exige una cantidad mayor que cero.

## Ejemplo

Guarda el código como `ejemplo_validacion_183.py` en Unidad 8. Usa Python básico, sin imports ni paquetes adicionales.

```python
def validar_minutos(minutos):
    if type(minutos) is not int:
        raise ValueError("minutos debe ser un entero")
    if minutos < 0:
        raise ValueError("minutos debe ser mayor o igual a cero")
    return minutos


for valor in (0, "15", True, -1):
    try:
        print(f"{valor!r} aceptado:", validar_minutos(valor))
    except ValueError as error:
        print(f"{valor!r} rechazado:", error)
```

`type(valor) is int` acepta enteros y excluye booleanos como `True`. Primero se comprueba el tipo y después se compara el valor con cero. En este ejemplo, cero minutos se acepta. La sintaxis `!r` hace visibles las comillas de `"15"` al imprimir. El `try` y su `except` permiten probar todos los casos en una ejecución.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_validacion_183.py
```

## Tu práctica

1. Crea `183_validar_esquema.py` con una función `validar_fila(fila)`. Recibe un diccionario como los que devolvía el 182. Valida la presencia de `origen`, `pedido_id`, `canal`, `producto_id` y `cantidad`. El campo `canal` ya debe existir en esta etapa porque al aplanar asignaste `sin_canal` si venía ausente.
2. Para los cuatro campos de texto, comprueba que sean cadenas y que contengan texto después de quitar los espacios de los extremos con `.strip()`. `isinstance(valor, str)` sirve para comprobar el tipo antes de llamar a `.strip()`.
3. Para `cantidad`, comprueba primero que sea un entero y después que sea mayor que cero. Si falla una regla, lanza `ValueError` con un mensaje que incluya el campo y el motivo. Si todo es válido, devuelve la fila con sus valores originales.
4. Usa esta fila base y crea una copia para cada caso inválido. Puedes usar `fila_valida.copy()` y luego modificar o quitar una clave de la copia.

```python
fila_valida = {
    "origen": "api_pedidos",
    "pedido_id": "P101",
    "canal": "web",
    "producto_id": "A1",
    "cantidad": 2,
}
```

| Caso | Resultado esperado |
| --- | --- |
| Fila original | Devuelve la fila |
| Sin la clave `producto_id` | `ValueError` por campo ausente |
| `canal = "   "` | `ValueError` por texto vacío |
| `cantidad = "2"` | `ValueError` por tipo incorrecto |
| `cantidad = True` | `ValueError` por tipo incorrecto |
| `cantidad = 0` | `ValueError` por la regla de cantidad positiva |

Ejecuta desde PowerShell en Unidad 8. Muestra el resultado de cada caso y captura `ValueError` alrededor de cada llamada para poder recorrerlos todos.

```powershell
& "..\.venv\Scripts\python.exe" .\183_validar_esquema.py
```

## Preguntas de comprensión

1. ¿Por qué `"2"` y `0` se rechazan por motivos distintos?
2. ¿Por qué conviene comprobar el tipo de `cantidad` antes de compararla con cero?
