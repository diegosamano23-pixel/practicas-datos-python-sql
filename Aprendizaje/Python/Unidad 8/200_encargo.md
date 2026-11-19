# Ejercicio 200. Recuperarse de un fallo y reprocesar

Una falla puede ocurrir después de transformar los datos y antes de terminar la carga. En este ejercicio provocarás un error controlado en ese punto, comprobarás que el archivo final anterior sigue intacto y después ejecutarás el mismo lote correctamente.

La falla será simulada con `OSError`. No representa una caída real del disco; sirve para comprobar de manera repetible qué ocurre cuando una operación falla. No se instala ningún paquete.

## Ejemplo: capturar y volver a intentar una operación

Guarda esto como `ejemplo_reintento_200.py` en Unidad 8:

```python
def leer_muestra(fallar=False):
    if fallar:
        raise OSError("Falla temporal simulada")
    return ["fila válida"]


try:
    resultado = leer_muestra(fallar=True)
except OSError as error:
    print("Falló el primer intento:", error)
    resultado = leer_muestra()

print(resultado)
```

La primera llamada lanza `OSError`. `except` recibe ese error y hace un segundo intento sin activar la falla. Ese intento devuelve la fila. Un reintento debe tener un límite; si el error continúa, el programa debe detenerse e informar el problema.

## Tu práctica

Continúa en `198_pipeline.py`, que ahora integra el JSON y el CSV. Antes de modificar el programa, confirma que existe el archivo final de cinco filas generado en el 199.

### Paso 1. Añade un interruptor de fallo simulado

Modifica `ejecutar_pipeline()` para recibir un cuarto parámetro llamado `simular_fallo`, con valor por defecto `False`. Después de transformar las filas y justo antes de llamar a `guardar_json_completo()`, agrega una condición que, cuando `simular_fallo` sea verdadero, lance `OSError` con un mensaje claro.

En las ejecuciones normales el valor por defecto debe permitir que el pipeline funcione como antes.

### Paso 2. Conserva los bytes de la salida previa

En el bloque principal, crea un `Path` para la salida actual de 199 y guarda su contenido con `read_bytes()` en una variable llamada `antes`. Esta operación debe ocurrir antes del intento que fallará.

Llama al pipeline con `simular_fallo=True` dentro de `try`. Captura `OSError` e imprime el mensaje. Luego vuelve a leer los bytes de la salida y compara el resultado con `antes`. Debe dar `True`; el fallo ocurrió antes de publicar un nuevo archivo.

### Paso 3. Reintenta el lote

Después de comprobar que la salida anterior sigue intacta, llama otra vez al pipeline con `simular_fallo=False`. Imprime el resumen y confirma que la salida final todavía contiene cinco filas: tres del JSON y dos del CSV.

Comprueba también que las claves `(origen, pedido_id, producto_id)` sean únicas. Puedes construir un conjunto con esas tres columnas y comparar su tamaño con el número de filas cargadas. Los dos conteos deben ser 5.

Ejecuta desde la carpeta `Aprendizaje` con el entorno virtual activo:

```powershell
py ".\Python\Unidad 8\198_pipeline.py"
```

## Preguntas de comprensión

1. ¿En qué punto se simula el fallo y por qué se coloca antes de guardar?
2. ¿Qué demuestra que `antes == despues` sea `True`?
3. ¿Por qué el reintento no debe agregar otras cinco filas al archivo anterior?
