import sqlite3

conexion = sqlite3.connect("inventario.db")
nombre = input("Ingrese el producto a buscar: ")
filas = conexion.execute(
    "SELECT id, nombre, cantidad, precio FROM productos WHERE nombre = ?",
    (nombre,)
).fetchall()

if filas==[]:
    print("Producto no encontrado")
else:
    print(filas)

conexion.close()
