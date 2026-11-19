## REQUISITOS DEL PROGRAMA DE GESTIÓN DE INVENTARIOS EN BASE DE DATOS SQL

## Requisito 1
- Agregar una base de datos nueva si no existe o si el usuario desea hacerlo
- Prueba: Al momento de que el usuario pone un 0, o que el programa no detecta bases de datos, se le pide al usuario crear una base de datos, una vez ingresando el nombre (Ejmeplo: ventas_generales) sin el .db, se crea automáticamente la base de datos y la tabla de productos con id, nombre, categoria, cantidad, precio e importe.

## Requisito 2
- Salir del programa si así se desea.
- Prueba: El usuario ingresa la opción 6 y sale del programa exitosamente.

## Requisito 3
- Agregar un nuevo producto
- El usuario ingresa la opción de ingresar producto, y el programa te va pidiendo la información.
- Agregar un producto: Nombre: Goma, Categoria: Papeleria, Cantidad: 5, Precio: 2, Importe: 10

## Requisito 4
- Actualizar un producto
- El usuario ingresa la opción de actualizar un producto, el programa muestra la base de datos, el usuario selecciona el id y el programa va mostrando los valores actuales y el usuario puede o darle enter para conservar su valor o poner un valor nuevo.
- Al actualizar la cantidad de computadora de 2 a 1, reinicio el programa y seguirá mostrando 1.

## Requisito 5
- Eliminar un producto
- El usuario ingresa la opción de eliminar un producto, el programa muestra la base de datos, el usuario selecciona el id y el programa hace una pregunta de confirmación, si el usuario confirma, el producto se elimina si el id existe.
- Al borrar producto de computadora, al salir del programa ya no se mostrará.

## Requisito 6:
- Consultar y mostrar el valor total de una base de datos.
- Con computadora con cantidad de 2 y precio de 15000, y silla con cantidad de 2 y precio de 1200, debe de mostrar un total de base de datos de 32400

## Requisito 7:
- Buscar un producto sin necesidad de modificarlo
- Consultar el id 1, mostrará el producto de computadora. Si se consulta el ID 3, el programa muestra que ese producto no existe.
