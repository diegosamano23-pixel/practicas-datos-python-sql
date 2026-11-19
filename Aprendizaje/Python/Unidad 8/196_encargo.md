# Ejercicio 196. Reconciliar el origen con las salidas

Después de procesar una fuente hay que comprobar dónde terminó cada registro. La reconciliación compara el origen con los datos aceptados y rechazados. Revisaremos tres cosas: conteos, identificadores y suma de importes.

## Ejemplo: cobertura y separación de IDs

Un `set` guarda valores únicos. El operador `|` une conjuntos. `isdisjoint()` comprueba que dos conjuntos no compartan valores. Guarda este ejemplo como `ejemplo_reconciliacion_196.py` en Unidad 8 y ejecútalo:

```python
ids_origen = {"A1", "B2", "C3"}
ids_aceptados = {"A1", "C3"}
ids_rechazados = {"B2"}

print(ids_origen == ids_aceptados | ids_rechazados)
print(ids_aceptados.isdisjoint(ids_rechazados))
```

Ambas líneas deben mostrar `True`. La primera confirma que aceptados y rechazados cubren los IDs del origen. La segunda confirma que un ID no aparece en ambas salidas.

## Tu práctica

Guarda el programa como `196_reconciliacion.py` en Unidad 8. Los registros rechazados conservan el importe conocido para que también pueda verificarse la suma.

### Paso 1. Copia estos datos dentro del bloque principal

```python
origen = [
    {"venta_id": "V901", "importe": 120.0},
    {"venta_id": "V902", "importe": 50.0},
    {"venta_id": "V903", "importe": 80.0},
    {"venta_id": "V904", "importe": 30.0},
]

aceptados = [
    {"venta_id": "V901", "importe": 120.0},
    {"venta_id": "V903", "importe": 80.0},
]

rechazados = [
    {"venta_id": "V902", "importe": 50.0, "motivo": "falta producto_id"},
    {"venta_id": "V904", "importe": 30.0, "motivo": "fecha inválida"},
]
```

### Paso 2. Crea una función para obtener los IDs

Antes del bloque principal, define `obtener_ids(filas)`. Crea un conjunto vacío, recorre las filas, agrega el valor de `venta_id` al conjunto y devuélvelo después del ciclo. Llámala una vez para cada lista.

La sintaxis para agregar un elemento a un conjunto es `ids.add(valor)`. Un conjunto elimina repeticiones, por eso también revisarás los conteos por separado.

### Paso 3. Crea una función para sumar importes

Define `sumar_importes(filas)`. Inicia un acumulador en `0`, recorre las filas y suma `fila["importe"]`. Devuelve el acumulador después del ciclo. Llámala para origen, aceptados y rechazados.

### Paso 4. Calcula los controles

En el bloque principal, comprueba estas condiciones:

1. El número de filas de origen debe ser igual al número de aceptados más el número de rechazados.
2. Los IDs del origen deben ser iguales a la unión de los IDs aceptados y rechazados.
3. Los conjuntos de IDs aceptados y rechazados deben ser disjuntos.
4. La suma del origen debe ser igual a la suma de aceptados más rechazados.

Imprime cada resultado con una etiqueta clara. Deben dar `True`. También imprime los conteos y las sumas para que se puedan revisar los valores, no solo los booleanos.

Los conteos esperados son 4 en el origen, 2 aceptados y 2 rechazados. Los importes esperados son 280.0 en el origen, 200.0 aceptados y 80.0 rechazados.

Ejecuta desde la carpeta `Aprendizaje` con el entorno virtual activo:

```powershell
py ".\Python\Unidad 8\196_reconciliacion.py"
```

## Preguntas de comprensión

1. ¿Por qué comprobar solo que hay 4 filas procesadas no demuestra que sean los mismos 4 registros del origen?
2. ¿Qué error detecta comprobar que aceptados y rechazados sean disjuntos?
3. Si los importes coinciden pero falta un ID, ¿podemos concluir que la carga está correcta? Explica.
