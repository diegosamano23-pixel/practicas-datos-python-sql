# Proyecto 5: integración de pedidos

## Objetivo

Este programa procesa pedidos de dos fuentes distintas. Lee un JSON y un CSV, organiza los datos en filas, limpia los textos y guarda el resultado en un nuevo archivo JSON. También comprueba que el archivo guardado coincida con los datos procesados.

## Fuentes

- El JSON está en `188_datos/bruto/fecha=2026-11-11/pedidos.json`. Contiene pedidos anidados y sus detalles. Se identifica con el origen `api_pedidos`.
- El CSV está en `199_datos/bruto/ventas_sucursal.csv`. Contiene ventas de una sucursal en formato de filas. Se identifica con el origen `archivo_sucursal`.

El campo `origen` indica de dónde viene cada fila y permite distinguir las dos fuentes después de unir sus datos.

## Proceso

1. Se leen los dos archivos con codificación UTF-8.
2. Los pedidos del JSON se aplanan para crear una fila por cada detalle. Si falta un campo obligatorio, el proceso marca un error.
3. Las filas del CSV se leen con `csv.DictReader`. Su cantidad se convierte de texto a número entero.
4. Se unen las filas, se limpian los textos y se eliminan los duplicados exactos.
5. El resultado se escribe primero en un archivo temporal y después se coloca en la ruta final. Luego se vuelve a leer para comprobar que coincide con los datos transformados.

## Resultado

El archivo final queda en `199_datos/procesado/fecha=2026-11-11/filas.json` y contiene cinco filas, tres provenientes del JSON y dos del CSV.

| Campo | Significado |
| --- | --- |
| `origen` | Fuente de la fila |
| `pedido_id` | Identificador del pedido |
| `canal` | Canal donde se registró el pedido |
| `producto_id` | Identificador del producto |
| `cantidad` | Unidades del producto |

Cuando se vuelve a ejecutar el pipeline, se reemplaza el archivo procesado completo. No se agregan las mismas cinco filas al final del archivo.

## Requisitos

Se usó Python 3.14.5. El programa utiliza módulos incluidos con Python: `csv`, `json`, `logging`, `pathlib`, `tempfile`, `time` y `uuid`. No requiere paquetes externos ni un archivo `requirements.txt`.

## Ejecución y verificación

Abre PowerShell en la carpeta `Aprendizaje`. Ejecuta primero el pipeline y luego el verificador:

```powershell
py -S ".\Python\Unidad 8\198_pipeline.py"
py -S ".\Python\Unidad 8\202_verificar_salida.py"
```

La opción `-S` evita cargar paquetes externos instalados. El pipeline debe registrar el inicio y un resumen con los conteos, la ruta final y la duración. El verificador debe mostrar `Todas las comprobaciones pasaron correctamente`.

## Recuperación ante un fallo

En el ejercicio 200 se agregó el parámetro `simular_fallo` para provocar un error antes de guardar. La práctica guarda los bytes del archivo final, ejecuta el fallo y vuelve a leerlos. Si ambos valores son iguales, el archivo procesado anterior se conservó. Después se vuelve a ejecutar el pipeline con `simular_fallo=False`; el archivo se reemplaza con el resultado correcto y sigue teniendo cinco filas.

## Límites

Los datos son de práctica y los archivos se leen desde rutas locales. El pipeline todavía no carga datos a PostgreSQL ni consulta una API en vivo. La fecha y las rutas usadas en este ejercicio están definidas en el programa.
