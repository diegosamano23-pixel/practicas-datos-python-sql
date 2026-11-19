# Ejercicio 184. Rechazos y motivos

En el 183 validaste una fila a la vez. Si el pipeline recibe un lote de filas, puede guardar las válidas para la carga y conservar las rechazadas junto con el motivo. Un **código de rechazo** es una etiqueta fija que permite contar o agrupar fallos. El mensaje puede dar detalles al leer un caso.

**Reconciliar conteos** significa comprobar que cada fila de entrada se registró como aceptada o rechazada. La suma de ambas debe coincidir con el tamaño del lote.

## Ejemplo

Guarda el bloque como `ejemplo_rechazo_184.py` en Unidad 8. Usa Python básico.

```python
class ErrorValidacion(ValueError):
    def __init__(self, codigo, campo, mensaje):
        super().__init__(mensaje)
        self.codigo = codigo
        self.campo = campo


def validar_fecha(registro):
    if "fecha" not in registro:
        raise ErrorValidacion("CAMPO_AUSENTE", "fecha", "Falta la fecha")


try:
    validar_fecha({"cliente": "Ana"})
except ErrorValidacion as error:
    print(error.codigo, error.campo, str(error))
```

`class ErrorValidacion(ValueError)` crea un tipo de error a partir de `ValueError`. `super().__init__(mensaje)` guarda el mensaje en la excepción base para poder leerlo con `str(error)`. `self.codigo` y `self.campo` guardan datos adicionales que puedes consultar directamente en el `except`. El ejemplo imprime `CAMPO_AUSENTE fecha Falta la fecha`.

```powershell
& "..\.venv\Scripts\python.exe" .\ejemplo_rechazo_184.py
```

## Tu práctica

1. Crea `184_rechazos.py`. Reutiliza la clase del ejemplo y copia `validar_fila()` del 183 en ese archivo. Conserva sus reglas y cambia cada `raise ValueError(...)` por `raise ErrorValidacion(codigo, campo, mensaje)`.

| Problema | Código |
| --- | --- |
| Falta un campo obligatorio | `CAMPO_AUSENTE` |
| Un campo tiene el tipo incorrecto | `TIPO_INVALIDO` |
| Un campo de texto está vacío o contiene solo espacios | `TEXTO_VACIO` |
| La cantidad es cero o negativa | `CANTIDAD_NO_POSITIVA` |

2. Escribe `separar_filas(filas)`. Recibe una lista de filas y devuelve dos listas, `aceptadas` y `rechazadas`. Recorre las filas en orden. Llama a `validar_fila()` dentro de un `try` en cada vuelta. Agrega la fila válida a `aceptadas`. Si capturas `ErrorValidacion`, agrega a `rechazadas` un diccionario con `fila` (copia de la fila original), `codigo`, `campo` y `motivo` (el mensaje de la excepción). Después sigue con la siguiente fila.
3. Forma un lote con los seis casos del 183. Pon la fila válida al final para comprobar que se sigue procesando después de los errores. Muestra los motivos de rechazo y estos conteos: `6 recibidas`, `1 aceptada` y `5 rechazadas`.
4. Comprueba con `len(aceptadas) + len(rechazadas) == len(filas)` que los conteos coinciden. Debe haber dos casos de `TIPO_INVALIDO` y uno de cada uno de los otros tres códigos.

```powershell
& "..\.venv\Scripts\python.exe" .\184_rechazos.py
```

## Preguntas de comprensión

1. ¿Por qué conviene guardar un código fijo además de un mensaje que nombre el campo?
2. Si mueves el `try` fuera del `for`, ¿qué pasaría con la fila válida que está al final del lote cuando falla la primera?
