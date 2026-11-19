## Funcionamiento general del programa

Para que este programa funcione es necesario que el usuario tenga instalado pandas, si no lo tiene instalado correr esto en la terminal:
py -m pip install pandas

La línea anterior instala la biblioteca pandas.

Una vez que ya se tiene la biblioteca instalada, en la terminal se debe de abrir la carpeta donde se encuentra el programa y para ejecutarlo se debe poner lo siguiente:

py analizador_ventas.py

Este programa ofrece crear distintos archivos .csv donde el usuario tenga registradas ventas muy generalizadas.
El encabezado general de cada archivo .csv es: producto,categoria,cantidad,precio.
El usuario ingresará los datos que piden estos encabezados, por ejemplo: Plumon, Papeleria, 4, 30

En el menú de la consola se podrá consultar los archivos de ventas .csv, el usuario tendrá que elegir con cuál trabajar o si desea agregar una nueva. Una vez seleccionada la opción el usuario podrá Agregar, Eliminar, Modificar o Generar un reporte de las ventas de un archivo.

1. Venta válida
    -Requisito: El programa debe de calcular cantidad * precio para una fila válida
    -Prueba: con Cuaderno, cantidad 2 y precio 25, el importe esperado es 50
2. Fila inválida
    -Requisito: El programa debe de mostrar al usuario las filas inválidas.
    -Prueba: con Goma, cantidad 0, debe de mostrar que es una cantidad inválida y no debe de sumarse ni contarse como válida.
3. Total por categoría
    -Requisito: El programa debe de calcular el valor total por cada categoría.
    -Prueba: Con ventas_caro.csv, Papelería contiene la venta de Hoja. 100 unidades * 0.5 de precio = 50. El total esperado para Papelería es de 50. El total general esperado del archivo es 1005 (Ropa 620 + Comida 335 + Papelería 50)
