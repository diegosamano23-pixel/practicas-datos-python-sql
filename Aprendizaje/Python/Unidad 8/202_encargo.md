# Ejercicio 202. Entregar y verificar el proyecto

Un pipeline se debe poder ejecutar desde un entorno limpio y otra persona debe entender cómo usarlo. En esta práctica documentarás el proyecto 5, agregarás una verificación automática de su salida y lo ejecutarás sin cargar paquetes externos.

El pipeline usa solo módulos de la biblioteca estándar: `csv`, `json`, `logging`, `pathlib`, `tempfile`, `time` y `uuid`. No hace falta crear `requirements.txt` con paquetes de terceros; el README debe indicar que no hay dependencias externas.

## Sintaxis nueva: `assert`

Una aserción comprueba una condición. Si es falsa, Python detiene la ejecución y muestra `AssertionError` con el mensaje que agregaste.

```python
filas = [3, 4, 5]
assert len(filas) == 3, "El conteo no coincide"
print("Comprobación correcta")
```

Si cambias la condición a `len(filas) == 4`, verás el error y no se ejecutará el `print`. `assert` sirve para comprobaciones de desarrollo; los errores que debe manejar el pipeline siguen usando excepciones y `logging`.

## Tu práctica

### Paso 1. Crea las comprobaciones de salida

Crea `202_verificar_salida.py` en Unidad 8. Importa `json` y `Path`. Usa `Path(__file__).resolve().parent` para ubicar el archivo procesado de 199:

```text
199_datos/procesado/fecha=2026-11-11/filas.json
```

Abre el JSON con `encoding="utf-8"` y cárgalo con `json.load()`. Después agrega aserciones para comprobar:

1. El archivo existe y contiene cinco filas.
2. Hay tres filas cuyo origen es `api_pedidos` y dos cuyo origen es `archivo_sucursal`.
3. Todas las filas tienen las columnas `origen`, `pedido_id`, `canal`, `producto_id` y `cantidad`.
4. Todas las cantidades son enteros.
5. Las claves formadas por `(origen, pedido_id, producto_id)` no están repetidas.

Puedes usar `sum(1 for fila in filas if condición)` para contar filas que cumplen una condición. Para revisar todas las filas, puedes usar `all(condición for fila in filas)`. Para contar claves únicas, construye un `set` con esas tres columnas y compara su tamaño con el total de filas. Agrega un mensaje al final indicando que las comprobaciones pasaron.

### Paso 2. Escribe el README

Crea `README_Proyecto_5.md` en Unidad 8 y redacta con tus palabras estas secciones:

- **Objetivo:** qué hace el pipeline.
- **Fuentes:** rutas de entrada JSON y CSV, y qué representa cada una.
- **Flujo:** extracción, aplanado/validación, transformación, carga y verificación.
- **Salida:** ruta, columnas, conteos esperados y significado de `origen`.
- **Requisitos:** versión de Python usada y aclaración de que no hay paquetes externos.
- **Ejecución:** comandos de abajo, desde qué carpeta se ejecutan y resultado esperado.
- **Recuperación:** cómo se simula el error del 200 y qué comprueba que el archivo anterior se conserva.
- **Límites:** los datos son de práctica, las fuentes son locales y todavía no se carga a PostgreSQL.

No escribas credenciales ni rutas absolutas de tu computadora. Si cambias la fecha, actualiza también las rutas y la salida esperada.

### Paso 3. Ejecuta desde un entorno sin paquetes externos

Abre PowerShell en la carpeta `Aprendizaje` y ejecuta primero el pipeline y luego las comprobaciones:

```powershell
py -S ".\Python\Unidad 8\198_pipeline.py"
py -S ".\Python\Unidad 8\202_verificar_salida.py"
```

`-S` le indica a Python que no cargue paquetes de terceros instalados en `site-packages`. Los módulos de biblioteca estándar siguen disponibles. El pipeline debe terminar con registros `INFO`; el verificador debe indicar que pasaron las comprobaciones. Si una aserción falla, revisa el mensaje y el archivo generado.

## Preguntas de comprensión

1. ¿Por qué el modo `-S` ayuda a comprobar que el proyecto no depende de paquetes que olvidaste documentar?
2. ¿Qué detectan las comprobaciones de IDs únicos que no detectaría solo verificar que haya cinco filas?
3. ¿Por qué el README no debe afirmar que el pipeline carga a PostgreSQL si actualmente escribe un archivo JSON?
