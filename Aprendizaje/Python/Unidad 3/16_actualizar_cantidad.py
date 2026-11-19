import sqlite3

conexion = sqlite3.connect("inventario.db")
while(True):
    id = input("Ingrese el id del producto: ")
    try:
        id = int(id)
        if id <= 0:
            print("El id son números enteros positivos en este caso. ")
            continue
        else:
            break
    except ValueError:
        print("El id son números enteros positivos en este caso.")
        continue
while(True):
    cantidad = input("Ingrese la nueva cantidad: ")
    try:
        cantidad = int(cantidad)
        if cantidad < 0:
            print("La cantidad debe de ser mayor a o igual a 0.")
            continue
        else:
            break
    except ValueError:
        print("La cantidad debe de ser un número entero mayor o igual que cero.")
        continue

cursor = conexion.execute(
    "UPDATE productos SET cantidad = ? WHERE id = ?",
    (cantidad, id)
)
conexion.commit()
if cursor.rowcount == 0:
    print(f"No se encontró ningun producto con el id: {id} ")
else:
    print("Cambio registrado exitosamente")
    filas = conexion.execute(
        "SELECT id, nombre, cantidad, precio FROM productos WHERE id = ?",
        (id,)
    ).fetchall()
    print(filas)

conexion.close()
