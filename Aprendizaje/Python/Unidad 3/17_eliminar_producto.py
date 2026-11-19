import sqlite3

conexion = sqlite3.connect("inventario_practica.db")

while(True):
    id = input("Ingrese el id del producto a eliminar: ")
    try:
        id = int(id)
        if id <= 0:
            print("El id debe de ser un número entero positivo")
            print("-------------------------------------------")
            continue
        else:
            break
    except ValueError:
        print("El id debe se ser un número entero positivo.")

filas = conexion.execute(
    "SELECT id, nombre, cantidad, precio FROM productos WHERE id = ?",
    (id,)
).fetchall()

if filas == []:
    print("No se encontró ningún producto con el id introducido.")
else:
    print(filas)
    print("---------------------------------")
    while(True):
        op = input("¿Confirma la acción? s/n: ")
        if op == "s":
            print("Eliminando producto. . .")
            cursor = conexion.execute(
                "DELETE FROM productos WHERE id = ?",
                (id,)
            )
            conexion.commit()
            if cursor.rowcount != 0:
                print("Producto eliminado exitosamente!")
                print("--------------------------------")
                print("Productos restantes:")
                filas = conexion.execute(
                    "SELECT id, nombre, cantidad, precio FROM productos"
                ).fetchall()
                print(filas)
            else:
                print("Ocurrió un error.")
            break
        elif op == "n":
            print("Acción cancelada, saliendo. . . ")
            break
        else:
            print("Seleccione una opción válida. ")
            continue

conexion.close()
