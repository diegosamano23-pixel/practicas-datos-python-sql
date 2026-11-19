# Ejercicio 197. Parámetros y códigos de salida

Hasta ahora, para cambiar la ruta o la fecha de un análisis editabas valores dentro del archivo. Una **interfaz de línea de comandos (CLI)** permite recibir esos datos al ejecutar el programa. Así puedes usar el mismo programa con otro archivo o periodo sin modificar su código.

## Ejemplo: recibir una opción

`argparse` viene incluido en Python, no necesitas instalarlo. Guarda este ejemplo como `ejemplo_cli_197.py` en Unidad 8:

```python
import argparse

parser = argparse.ArgumentParser(description="Muestra el nombre del proceso")
parser.add_argument("--nombre", required=True, help="Nombre del proceso")
args = parser.parse_args()
print(args.nombre)
```

En PowerShell, desde la carpeta `Aprendizaje`, ejecútalo así:

```powershell
py ".\Python\Unidad 8\ejemplo_cli_197.py" --nombre resumen
```

`add_argument()` registra una opción. `--nombre` es el texto que se escribe en la terminal y `required=True` exige que se proporcione. `parse_args()` lee los argumentos y los guarda en `args`; por eso el ejemplo imprime `args.nombre`. `--help` muestra la ayuda que genera `argparse`.

## Tu práctica

Guarda el programa como `197_validar_cli.py` en Unidad 8. El programa recibirá una ruta de archivo y una fecha de inicio. No procesará las ventas todavía; verificará que los parámetros sean válidos y comunicará el resultado con un código de salida.

### Paso 1. Prepara los argumentos

Al inicio importa `argparse`, `date` desde `datetime` y `Path` desde `pathlib`. Antes del bloque principal, define una función `leer_argumentos()` que:

1. Cree un `ArgumentParser` con una descripción breve.
2. Agregue `--archivo` y `--fecha-inicio`, ambos obligatorios, con `help` claro.
3. Llame a `parse_args()` y devuelva el resultado.

Pon cada `add_argument()` en una línea separada para distinguir sus opciones.

### Paso 2. Valida la fecha y la ruta

En el bloque principal, llama a `leer_argumentos()`. Convierte el texto de `fecha_inicio` a una fecha con `date.fromisoformat()`. Si provoca `ValueError`, muestra un mensaje que indique el formato esperado y termina con `raise SystemExit(2)`.

Convierte el texto de `archivo` en un objeto `Path`. Si `ruta.is_file()` es falso, muestra qué archivo no se encontró y termina con `raise SystemExit(1)`.

Si ambas validaciones pasan, imprime que la configuración es válida junto con la ruta y la fecha, y termina con `raise SystemExit(0)`. Los códigos son números para quien ejecuta el programa: `0` significa éxito; `1` y `2` distinguen estos dos tipos de error.

### Paso 3. Comprueba los tres casos

Desde la carpeta `Aprendizaje`, usa un archivo que sí exista, por ejemplo `196_reconciliacion.py`:

```powershell
py ".\Python\Unidad 8\197_validar_cli.py" --archivo ".\Python\Unidad 8\196_reconciliacion.py" --fecha-inicio 2026-11-01
$LASTEXITCODE
```

El código de salida debe ser `0`. Luego prueba una fecha imposible como `2026-02-30`; debe terminar con código `2`. Por último usa una ruta que no exista y una fecha válida; debe terminar con código `1`.

`$LASTEXITCODE` es una variable de PowerShell que muestra el código de salida del último programa ejecutado. No forma parte del código Python.

## Preguntas de comprensión

1. ¿Por qué recibir la ruta y la fecha como argumentos hace más reutilizable el programa?
2. ¿Qué información obtiene quien ejecuta el programa de los códigos `0`, `1` y `2`?
3. ¿Por qué conviene detener el programa antes de procesar datos si la fecha o la ruta no son válidas?
