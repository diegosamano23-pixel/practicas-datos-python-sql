# Ejercicio 168. Estructura de proyecto y rutas

## Qué es un pipeline de datos

Un pipeline es una serie de pasos conectados. Cada paso recibe datos, hace una tarea y deja un resultado que el siguiente paso puede usar. Lo importante es que puedes volver a aplicar el mismo proceso cuando llegan datos nuevos.

Imagina el reporte de ventas de la papelería. Cada semana recibes un archivo con los pedidos. Un pipeline sencillo podría hacer esto:

| Paso | Qué hace | Qué deja listo |
| --- | --- | --- |
| Extraer | Abre el archivo de ventas y lee sus registros. | Los registros que recibió. |
| Transformar | Valida cantidades y precios y calcula los importes. | Ventas limpias y un registro de los datos rechazados. |
| Cargar | Guarda las ventas limpias en PostgreSQL para consultarlas después. | Una tabla disponible para los reportes. |

A esa secuencia se le llama **ETL**, por *extraer, transformar y cargar*. Ya has practicado varias tareas por separado en el proyecto de la papelería. En esta unidad aprenderás a conectarlas y a comprobar que puedes repetir el proceso. Puedes empezar ejecutándolo a mano desde la terminal.

## Qué vas a practicar hoy

El 168 prepara el primer paso. Antes de limpiar datos, tu programa debe poder **encontrar y leer su archivo de entrada**. Separamos los archivos según su función:

- `src` guarda el código que hace el trabajo.
- `data` guarda el archivo que lee el código.
- `tests` guarda una comprobación de que la lectura devuelve lo esperado.

La carpeta actual de la terminal y la carpeta donde está guardado un archivo Python pueden ser distintas. Por ejemplo, si la terminal está en `demo`, la ruta relativa `data/saludo.txt` apunta a `demo/data/saludo.txt`. Si subes a la carpeta que contiene `demo`, la misma ruta relativa buscaría una carpeta `data` en ese nivel. El archivo Python sigue en `demo/src` en los dos casos. Por eso el ejemplo construye la ruta a partir de `__file__`.

## Entorno y ejemplo

`pathlib` y `unittest` vienen con Python. No necesitas instalar paquetes. Para probar el ejemplo, guarda este código en `demo/src/leer_saludo.py` y crea `demo/data/saludo.txt` con el texto `Hola`.

```python
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
entrada = raiz / "data" / "saludo.txt"
print(entrada.read_text(encoding="utf-8").strip())
```

`__file__` identifica el archivo Python que se está ejecutando. `Path(...).resolve()` obtiene su ruta absoluta. El primer `.parent` sube de `leer_saludo.py` a `src` y el segundo a `demo`. El operador `/` une componentes de una ruta. `.read_text()` devuelve el contenido como texto y `.strip()` quita el espacio y los saltos de línea de los extremos. [Python, pathlib](https://docs.python.org/3.14/library/pathlib.html).

### Qué sucede al ejecutar o importar

En una prueba te interesa importar una función para llamarla y revisar lo que devuelve. El bloque `if __name__ == "__main__":` reserva la demostración en pantalla para cuando ejecutas el archivo directamente. Por ejemplo:

```python
def saludar():
    return "Hola"

if __name__ == "__main__":
    print(saludar())
```

Si ejecutas ese archivo, ves `Hola`. Si lo importas desde una prueba, la función queda disponible y ese `print` no se ejecuta. La prueba puede llamar a `saludar()` y comparar el resultado por su cuenta.

## Tu práctica

Crea `168_proyecto_rutas` dentro de Unidad 8 con esta estructura.

```text
168_proyecto_rutas/
  data/
    pedidos.txt
  src/
    __init__.py
    leer_pedidos.py
  tests/
    test_leer_pedidos.py
```

1. En `pedidos.txt` guarda `P101`, `P102` y `P103`, uno por línea. Deja `src/__init__.py` vacío para declarar `src` como paquete.
2. En `leer_pedidos.py` escribe una función `leer_pedidos()` que localice el archivo a partir de `__file__`, lea su texto en UTF-8 y devuelva la lista de identificadores. `.splitlines()` separa un texto por saltos de línea. Con `if __name__ == "__main__":`, imprime el resultado solo cuando ejecutes el archivo directamente.
3. En `test_leer_pedidos.py` importa con `from src.leer_pedidos import leer_pedidos`. Reutiliza `unittest.TestCase` y `self.assertEqual` para comparar el resultado con la lista esperada. Desde la raíz del proyecto, ejecuta `py -m unittest discover -s tests -v`. `discover` busca pruebas, `-s tests` señala dónde iniciar y `-v` muestra el nombre y resultado de la prueba.
4. Desde la raíz del proyecto ejecuta `py .\src\leer_pedidos.py`. Luego sube a Unidad 8 y ejecuta `py .\168_proyecto_rutas\src\leer_pedidos.py`. Comprueba que ambas ejecuciones devuelvan la misma lista. Si tienes un entorno virtual activado, puedes sustituir `py` por `python`.

- ¿Por qué `Path("data/pedidos.txt")` puede funcionar desde la raíz y fallar desde Unidad 8?
- ¿Qué cambia si importas `leer_pedidos` desde la prueba en lugar de ejecutar el archivo directamente?
