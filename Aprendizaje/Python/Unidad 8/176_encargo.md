# Ejercicio 176. Fixtures y aislamiento con archivos temporales

En el 175 comprobaste una función con entradas de texto. Ahora vas a probar una parte del pipeline que recibe una ruta de archivo y entrega códigos limpios. Una prueba **aislada** prepara sus propios datos para poder ejecutarse sola y repetirse, aunque cambien los archivos del proyecto.

Una **fixture** es un recurso que pytest prepara para una prueba. La fixture incorporada `tmp_path` entrega una carpeta temporal diferente a cada prueba que la solicita. Se pide escribiendo `tmp_path` como parámetro y pytest pasa un objeto `Path`. [Documentación de pytest sobre tmp_path](https://docs.pytest.org/en/stable/how-to/tmp_path.html).

## Ejemplo

Guarda el ejemplo como `test_ejemplo_estado.py` en Unidad 8. Usa el mismo pytest del 175. `tmp_path` viene con pytest y puedes solicitarla sin importarla ni instalar otro paquete.

```python
def leer_estado(ruta):
    return ruta.read_text(encoding="utf-8").strip()


def test_estado_activo(tmp_path):
    ruta = tmp_path / "estado.txt"
    ruta.write_text("activo\n", encoding="utf-8")
    assert leer_estado(ruta) == "activo"


def test_estado_pausado(tmp_path):
    ruta = tmp_path / "estado.txt"
    assert not ruta.exists()
    ruta.write_text("pausado\n", encoding="utf-8")
    assert leer_estado(ruta) == "pausado"
```

`tmp_path / "estado.txt"` construye una ruta. `ruta.write_text(..., encoding="utf-8")` escribe el texto y crea el archivo. `leer_estado(ruta)` recibe la ruta, lee el archivo como texto y devuelve su contenido limpio. Las dos pruebas usan el mismo nombre en carpetas distintas. Por eso la segunda puede comprobar que su archivo todavía no existe.

Desde PowerShell en Unidad 8, ejecútalo con el Python del 175. Debe mostrar `2 passed`.

```powershell
& "..\.venv\Scripts\python.exe" -m pytest -q .\test_ejemplo_estado.py
```

## Tu práctica

1. Crea `lectura_176.py` y define `iterar_codigos(ruta)`. Reutiliza la lectura por líneas y `yield` del 172. Omite líneas vacías o que solo tienen espacios. Para las demás, reutiliza `normalizar_codigo` con `from transformaciones_175 import normalizar_codigo`. Conserva el orden de las líneas.
2. En `test_lectura_176.py`, importa `pytest` e `iterar_codigos`. Escribe tres pruebas que pidan `tmp_path`. En cada una, construye `ruta = tmp_path / "pedidos.txt"`.

   - Archivo con `"  p101  \n\n   \n p102\n"`. Escríbelo con `write_text` y espera `["P101", "P102"]`.
   - Archivo vacío. Escribe `""` y espera `[]`.
   - Archivo ausente. Construye la ruta sin escribir nada y espera `FileNotFoundError`.

3. Usa `list(iterar_codigos(ruta))` para obtener los valores del generador dentro de cada prueba. En la prueba de archivo ausente, pon esa expresión dentro de `with pytest.raises(FileNotFoundError):`. La lectura comienza al recorrer el generador.
4. Ejecuta las pruebas dos veces. Debes obtener `3 passed` en cada ejecución.

```powershell
& "..\.venv\Scripts\python.exe" -m pytest -q .\test_lectura_176.py
```

## Preguntas de comprensión

1. ¿Por qué dos pruebas pueden usar el nombre `pedidos.txt` sin compartir el contenido?
2. En el caso del archivo ausente, ¿por qué hace falta recorrer el generador dentro de `pytest.raises`?
