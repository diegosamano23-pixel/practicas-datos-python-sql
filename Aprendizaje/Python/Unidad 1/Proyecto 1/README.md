# Registro de gastos

Programa de consola en Python para registrar gastos, consultar los registros guardados y calcular su total. Es el primer proyecto de práctica del portafolio.

## Requisitos

- Windows con Python 3.10 o posterior instalado. El programa usa `match`, disponible desde Python 3.10.
- No requiere paquetes externos.

## Cómo ejecutarlo

1. Abre esta carpeta (`Proyecto 1`) en Visual Studio Code.
2. Abre **Terminal → New Terminal** y comprueba que la terminal está en esta carpeta.
3. Ejecuta:

   ```powershell
   py registro_gastos.py
   ```

El menú se repite hasta elegir **4. Salir**.

## Opciones del menú

| Opción | Acción |
| --- | --- |
| 1. Agregar gasto | Pide un nombre y un monto y añade el gasto al archivo. |
| 2. Ver gastos | Muestra todos los gastos registrados. |
| 3. Ver total | Suma los montos guardados. |
| 4. Salir | Cierra el programa. |

Una opción fuera de `1` a `4` muestra un aviso y vuelve al menú.

## Datos guardados

El programa crea `gastos.txt` en la **carpeta desde la que se ejecuta el comando** al agregar el primer gasto. Cada línea contiene un nombre, el separador ` - ` y un monto. Por ejemplo:

```text
Comida - 25.0
Transporte - 10.0
```

El archivo permanece después de cerrar el programa, así que los gastos aparecen de nuevo en la siguiente ejecución. Si aún no existe, **Ver gastos** avisa que no hay registros y **Ver total** muestra `0`.

## Ejemplo de uso

1. Elige **1** y registra `Comida` con monto `25`.
2. Elige **1** y registra `Transporte` con monto `10`.
3. Elige **2** para ver ambas líneas.
4. Elige **3**: el total esperado es `35.0`.
5. Elige **4** para salir.

Puedes repetir los dos primeros pasos en ejecuciones separadas; el segundo gasto se añade sin borrar el primero.

## Validaciones y pruebas

- Un nombre vacío o compuesto solo de espacios se rechaza.
- El monto debe ser un número mayor que cero; entradas como `abc`, `0` y `-5` se rechazan sin guardar una línea.
- Los valores no finitos `nan` e `inf` también se rechazan.
- Se comprobó que un nombre como `Comida - cena` puede guardarse y que su monto sigue sumándose correctamente.
- Se probaron dos ejecuciones separadas con `Comida` por `25` y `Transporte` por `10`; ambos registros permanecieron y el total fue `35.0`.

Para repetir las pruebas desde cero, usa una **carpeta de prueba** sin `gastos.txt`, ya que cada ejecución con la opción 1 añade una línea nueva.

## Alcance actual

El programa registra nombre y monto, sin fecha ni categorías. Usa un archivo de texto local como almacenamiento; no incluye interfaz gráfica ni base de datos.
