## Informe de ventas de ejercicio 126 - Datos de práctica.

## Objetivo y fuentes

- El objetivo de la revisión es analizar las ventas del mes de Julio de 2026. Es necesario separar las ventas entre las aceptadas con las que se rechazan.
    - Se cumplió el objetivo: Gracias a las validaciones del programa se obtienen dos archivos: 126_filas_excluidas.csv y 126_ventas_julio_revisadas.csv, donde contienen ventas excluidas (por duplicadas o porque están fuera del rango) y ventas aceptadas, respectivamente.
- Para corroborar la información se tuvo en cuenta el archivo de 126_control_exportacion.md, el cual cuenta con la información suficiente para poder excluir las ventas.
    - Se excluyó la venta con el id = 105 con un importe de 330 porque el archivo de control mencionó explícitamente que la venta 105 tiene evidencia de un importe de 300. En caso de que no hayan habido 2 pedidos con el mismo id (en este caso 105), se hubiera buscado ese id y se hubiera reemplazado su importe al correcto.

## Problemas y decisiones

1. El primer problema encontrado fue el nombre de las categorias, la mayoría estan escritas de forma distinta; ya sea con mayúsculas, minúsculas, con combinacion de ambas o con espacios al inicio o al final.
    - Para resolverlo se hizo una normalización del texto: se limpiaron espacios al inicio y al final y se pasaron los caracteres a mayúscula, quedó registrado como "categoria_limpia".
2. Como segundo "problema", que en este caso no lo es tanto, fue que el archivo leyó las fechas como texto
    - Para resolverlo se convirtió la columna de fecha a formato date, con un formato de: "YYYY-MM-DD".
3. Por último, aunque ya lo mencioné, se encontró un pedido duplicado con un id de: 105.
    - Se consultó el archivo de control para verificar este pedido y poder dejar el que contiene el importe válido, en este caso, el de importe de 300.

## Resultados y exclusiones

1. La primer exclusión se hizo para solicitar los datos dentro del periodo de julio de 2026.
    - Como resultado se obtuvieron 11 registros.
2. La segunda exclusión se hizo para eliminar el pedido_id = 105 con un importe de 330.
    - Como resultado, en la  tabla de pedidos aceptados se redujo a 10, conservando el pedido 105 con importe de 300.
3. Se hicieron condiciones para verificar que los archivos son correctos:
    - Se verificó que la cantidad de registros del archivo original fuera igual a la suma de los registros excluidos más los registros aceptados.
        - Pasó la condición.
    - Se verificó que no existieran pedidos duplicados dentro del archivo de aceptados.
        - Pasó la condición.
    - Se verificó que la suma de los importes del archivo de aceptados sea igual a la suma de los importes del archivo del resumen por categoría.
        - Pasó la condición.
Al haber pasado las condiciones y al haber excluido lo antes mencionado, se obtuvieron los siguientes archivos:
- 126_resumen_categoria.csv (Contiene el resumen de pedidos del mes de julio de 2026, ordenado por categorías limpias)
- 126_ventas_julio_revisadas.csv (Contiene los pedidos que pasaron los filtros de exclusion, o sea, los pedidos válidos para el mes de julio de 2026)
- 126_filas_excluidas.csv (Contiene los pedidos que se excluyeron del reporte de ventas del mes de julio de 2026)

## Gráfico

Se eligió un boxplot para representar los importes y su comportamiento. Ya que tenemos importes con gran diferencia, lo que hizo el boxplot fue calcular los límites del IQR, sacar la mediana de los importes (del archivo 126_ventas_julio_revisadas.csv) y graficar el comportamiento de los datos.
- La mediana representa el valor central al ordenar los importes; aquí es 110. El 400 que queda por fuera representa una venta válida que sale de lo común de nuestros importes.

## Comprobaciones y límites.
Resultados obtenidos:
- Pedidos correspondientes al mes de julio de 2026: 10
- Importe total: $1560
- Distribución de pedidos e importe por categoría:
    - Limpieza: 3 pedidos con importe de $270.
    - Papeleria: 4 pedidos con importe de $390.
    - Tecnologia: 3 pedidos con importe de $900.

Al trabajar con datos únicamente con un mes se tiene como límite el trabajo de datos y su comportamiento a través del tiempo: puede ser que en ese mes hayan habido ventas muy bajas a comparación de los otros 11 meses, o que hayan sido muy altas, o que en realidad sí se comporten así; por lo tanto, lo mejor para analizar datos es mejor hacerlo en muestras más grandes.

Un límite real que tiene este código es que no verifica ni valida los importes, deja al usuario ingresar importes menores o iguales a 0.

## Ejecución

Para ejecutar el archivo es necesario poner la siguiente línea en la ventana de comandos:

```porwershell
.\.venv\Scripts\python.exe 126_revision_independiente.py
```
