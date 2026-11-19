# Ejercicio 173. Configuración y secretos

En el ejercicio anterior el archivo de pedidos se elegía en el código. Una **variable de entorno** es un valor con nombre que Python puede recibir de la terminal al arrancar. Así puedes indicar qué archivo usar en cada ejecución sin editar el programa. Un **secreto** es un dato sensible que da acceso a algo, como una contraseña o un token para una API. En esta práctica el token es ficticio.

## Ejemplo

Guarda este ejemplo como `ejemplo_modo.py` en Unidad 8. `os` viene con Python y puedes usarlo sin instalar paquetes.

```python
import os

modo = os.getenv("DEMO_MODO", "local")
print(modo)
```

`os.getenv` recibe el nombre de la variable y, opcionalmente, un valor por defecto. Si la variable existe, devuelve su valor como texto. Si falta, devuelve el valor por defecto o `None` si omitiste ese argumento. Una cadena vacía y una variable ausente se distinguen. [Python, os.getenv](https://docs.python.org/3.14/library/os.html#os.getenv).

En PowerShell, desde Unidad 8, ejecuta estas líneas. En una terminal donde aún no exista `DEMO_MODO`, la primera ejecución imprime `local` y la segunda imprime `pruebas`. PowerShell pasa el valor a los programas que ejecutas desde esa sesión. [Microsoft, variables de entorno en PowerShell](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables).

```powershell
py .\ejemplo_modo.py
$env:DEMO_MODO = "pruebas"
py .\ejemplo_modo.py
```

## Tu práctica

1. Crea `173_configuracion.py` en Unidad 8. Haz una función que lea `PEDIDOS_ARCHIVO` y `PEDIDOS_TOKEN` con `os.getenv`, sin valor por defecto. El primero indica el archivo de entrada y el segundo representa una credencial.
2. Valida ambos valores antes de mostrar el resultado. Si falta alguno o está vacío o solo tiene espacios, muestra un mensaje que nombre la variable y termina la ejecución. Recuerda comprobar que tienes texto antes de llamar a `.strip()`. Refuerzas funciones, condicionales y validación de entradas.
3. Con ambos valores válidos, muestra el archivo configurado y un mensaje como `Token configurado`. La práctica termina al validar la configuración, así que basta con mostrar la ruta.
4. Crea `173_config.example.txt` con el nombre de ambas variables y valores de ejemplo. Puedes usar `172_pedidos.txt` para el archivo y `<TOKEN_DE_PRUEBA>` para el token. Es una plantilla para documentar la configuración. Los valores que lee Python se definen en PowerShell.
5. En la misma terminal de Unidad 8, ejecuta estas líneas en orden. En la primera ejecución debe indicar que falta el token. En la segunda debe mostrar el archivo y confirmar el token sin imprimir su valor.

```powershell
$env:PEDIDOS_ARCHIVO = "172_pedidos.txt"
Remove-Item Env:PEDIDOS_TOKEN -ErrorAction SilentlyContinue
py .\173_configuracion.py
$env:PEDIDOS_TOKEN = "token_de_prueba"
py .\173_configuracion.py
```

## Preguntas de comprensión

1. ¿Qué devuelve `os.getenv("PEDIDOS_TOKEN")` si esa variable no existe? ¿Por qué conviene detectarlo antes de seguir?
2. ¿Para qué sirve la plantilla y por qué la salida solo confirma que el token está configurado?
