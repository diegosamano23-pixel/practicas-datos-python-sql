## Funcionamiento general del programa

Para ejecutar este programa se debe escribir en la consola, estando dentro de la carpeta del programa:
py gestor_inventarios.py

Este programa ofrece trabajar con datos genéricos de una tabla hecha por el programa: productos.
Se trabaja con bases de datos, por lo que los archivos leídos por este programa tienen extensión .db.
Los parámetros de la tabla productos son: id, nombre de producto, categoria, cantidad, precio e importe (el cual se calcula automáticamente.)
El usuario ingresará nombre, categoria, cantidad y precio; el id lo genera automáticamente SQL.
Por ejemplo: Computadora, Oficina, 1, 15000

En el menú de la consola se podrá consultar los archivos de inventario .db, el usuario tendrá que elegir con cuál trabajar o si desea agregar una nueva. Una vez seleccionada la opción el usuario podrá Agregar, Eliminar, Modificar, Consultar o Salir del programa.

1. Cantidad debe ser un entero mayor o igual a 0, el precio deberá de ser cualquier número mayor que 0.
    -Requisito: El programa debe de calcular cantidad * precio para el importe
    -Prueba: con Cuaderno, cantidad 2 y precio 25, el importe esperado es 50
2. Total por base de datos
    -Requisito: El programa debe de calcular el valor total por cada base de datos
    -Prueba: Con ventas_generales.db, el valor total debe de ser de 32400.
3. Menu general dentro del programa
    1. Agregar producto
    2. Actualizar producto
    3. Eliminar producto
    4. Consultar el total de una base de datos
    5. Consultar un producto
    6. Salir del programa
