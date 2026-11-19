# Ejercicio 193. Carga incremental y reconstrucción de referencia

En el ejercicio 192 elegiste qué pedidos volver a revisar. Ahora aplicarás un lote pequeño al destino y comprobarás que queda igual que si reconstruyeras la tabla completa desde la fuente. Esta comparación ayuda a detectar registros perdidos o valores que quedaron viejos.

## Antes del ejercicio: `dict.update()`

Un diccionario guarda pares de clave y valor. `update()` agrega claves nuevas y reemplaza el valor cuando la clave ya existe. Guarda este ejemplo como `ejemplo_carga_193.py` en la carpeta Unidad 8 y ejecútalo:

```python
existencias = {"pluma": 6, "lápiz": 10}
lote = {"pluma": 9, "regla": 4}

existencias.update(lote)
print(existencias)
```

El resultado debe ser `{'pluma': 9, 'lápiz': 10, 'regla': 4}`. `pluma` ya existía y recibe el valor del lote. `regla` se agrega. Aquí usamos `dict.update()` para simular, con pocos datos, la idea de insertar nuevos registros y actualizar los existentes.

## Tu práctica

Guarda el programa como `193_carga_incremental.py` en Unidad 8. La entrada es un destino con dos pedidos y un segundo lote con un pedido actualizado y uno nuevo. La salida debe ser igual a la referencia completa.

### Paso 1. Copia estos datos dentro del bloque principal

```python
destino_inicial = {
    "P301": {"importe": 120.0},
    "P302": {"importe": 80.0},
}

lote_nuevo = {
    "P302": {"importe": 95.0},
    "P303": {"importe": 40.0},
}

referencia_completa = {
    "P301": {"importe": 120.0},
    "P302": {"importe": 95.0},
    "P303": {"importe": 40.0},
}
```

`P302` ya estaba en el destino, pero el lote trae su importe actualizado. `P303` es nuevo. La referencia completa representa cómo debería quedar el destino después de aplicar el lote.

### Paso 2. Crea una función para aplicar el lote

Antes del bloque principal, define `aplicar_lote(destino, lote)`. Debe recorrer las claves del lote y actualizar el diccionario de destino con cada clave y su registro. Haz que la función modifique `destino` directamente.

Pista de sintaxis para recorrer las claves de un diccionario:

```python
for clave in lote:
    print(clave)
```

Dentro del ciclo, usa la clave actual para obtener el registro correspondiente de `lote` y asignarlo en `destino`. Después del ciclo, no necesitas devolver un valor porque la función modifica el diccionario recibido.

### Paso 3. Comprueba la carga

En el bloque principal, crea una copia de `destino_inicial` con `.copy()`, aplica `lote_nuevo` a esa copia y muestra:

1. El destino después de la carga.
2. La comparación entre ese destino y `referencia_completa`.

El segundo resultado debe ser `True`. El destino debe tener tres pedidos: P301 con 120.0, P302 con 95.0 y P303 con 40.0.

Ejecuta el programa desde la carpeta `Aprendizaje` con el entorno virtual activo:

```powershell
py ".\Python\Unidad 8\193_carga_incremental.py"
```

## Preguntas de comprensión

1. ¿Qué pasaría con P302 si el lote solo agregara claves que todavía no existen?
2. ¿Por qué comparar el destino incremental con la referencia completa ayuda a revisar la carga?
