# Ejercicio 198. Primer flujo completo de datos

Este es el primer ejercicio del proyecto 5. Vas a conectar en una sola ejecución las etapas que ya trabajaste:

1. **Extraer:** leer el JSON bruto.
2. **Validar y aplanar:** comprobar los campos necesarios y crear una fila por detalle.
3. **Transformar:** limpiar textos y quitar filas duplicadas exactas.
4. **Cargar:** guardar el resultado en otra ruta y comprobar que quedó completo.

Por ahora la salida será un archivo JSON. PostgreSQL y una segunda fuente se integrarán en los siguientes ejercicios. No se instala ningún paquete.

## Qué función hace cada etapa

- `aplanar_pedidos()` del 188 carga los campos del pedido y sus detalles en filas. También detecta campos obligatorios ausentes.
- `transformar_filas()` del 185 limpia textos y elimina duplicados exactos sin cambiar la lista original.
- `guardar_json_completo()` del 188 escribe en una ruta temporal y publica el archivo completo.
- `ejecutar_pipeline()` será la función nueva. Coordinará esas etapas en el orden correcto y comprobará el archivo final.

Para este primer armado, copia las tres funciones que ya hiciste en los ejercicios 185 y 188. Copia solamente las definiciones de función. No copies sus bloques `if __name__ == "__main__":`, porque este archivo tendrá su propio bloque principal.

## Tu práctica

Guarda el programa como `198_pipeline.py` en Unidad 8. Reutiliza el JSON bruto de `188_datos`; no lo edites ni lo muevas.

### Paso 1. Prepara las rutas

Importa `json` y `Path`. En el bloque principal, usa `Path(__file__).resolve().parent` para obtener la carpeta Unidad 8 y define `fecha = "2026-11-11"`.

Construye estas rutas a partir de esa carpeta:

```text
Entrada: 188_datos/bruto/fecha=2026-11-11/pedidos.json
Salida:  198_datos/procesado/fecha=2026-11-11/filas.json
```

Usa el operador `/` de `Path` para unir cada carpeta y nombre de archivo. No escribas una ruta absoluta de tu computadora.

### Paso 2. Prepara las funciones existentes

Debajo de los imports, copia `aplanar_pedidos()` desde `188_escritura_completa.py`, `transformar_filas()` desde `185_transformacion_determinista.py` y `guardar_json_completo()` desde `188_escritura_completa.py`.

Comprueba que la función de guardado reciba un objeto `Path` como destino y cree las carpetas necesarias. No cambies el comportamiento de las funciones originales.

### Paso 3. Coordina el flujo

Antes del bloque principal, define `ejecutar_pipeline(ruta_bruta, ruta_final)`. Dentro de esta función, realiza estos pasos en orden:

1. Abre `ruta_bruta` en modo lectura con `encoding="utf-8"` y carga el JSON con `json.load()`.
2. Pasa el diccionario leído a `aplanar_pedidos()`.
3. Pasa las filas obtenidas a `transformar_filas()`.
4. Guarda las filas limpias en `ruta_final` usando `guardar_json_completo()`.
5. Abre el archivo final y vuelve a leerlo con `json.load()`.
6. Si lo leído no es igual a las filas limpias, lanza `ValueError` con un mensaje claro.
7. Devuelve un diccionario pequeño con el conteo de filas aplanadas, el conteo cargado y la ruta final convertida a texto con `str(ruta_final)`.

La función debe devolver su resumen solo después de que la comprobación del archivo pase. Así, el bloque principal puede imprimir un resultado útil de la ejecución.

### Paso 4. Ejecuta el pipeline

En el bloque principal, llama a `ejecutar_pipeline(ruta_bruta, ruta_final)` e imprime el resumen devuelto. Luego abre `198_datos/procesado/fecha=2026-11-11/filas.json` en VS Code y comprueba sus filas.

Ejecuta desde la carpeta `Aprendizaje` con el entorno virtual activo:

```powershell
py ".\Python\Unidad 8\198_pipeline.py"
```

### Resultado esperado

El archivo final debe contener tres filas, en este orden:

| pedido_id | canal | producto_id | cantidad |
| --- | --- | --- | ---: |
| P101 | web | A1 | 2 |
| P101 | web | B2 | 1 |
| P102 | sin_canal | C3 | 4 |

Cada fila también conserva `origen` con el valor `api_pedidos`. P103 no genera una fila porque su lista de detalles está vacía. El JSON de entrada debe permanecer igual.

## Preguntas de comprensión

1. ¿Por qué se lee de nuevo el archivo final antes de devolver el resumen?
2. ¿Qué problema habría si guardáramos el resultado encima del JSON bruto?
3. ¿Por qué `ejecutar_pipeline()` llama las funciones en ese orden?
