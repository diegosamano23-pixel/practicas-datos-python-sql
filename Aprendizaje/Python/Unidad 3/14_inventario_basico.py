import sqlite3

conexion = sqlite3.connect("inventario.db")
conexion.execute(
    "CREATE TABLE IF NOT EXISTS productos (id INTEGER PRIMARY KEY, nombre TEXT, cantidad INT, precio FLOAT)"
)
while(True):
    op = input("¿Desea introducir un producto? Sí = 1, No = 0: ")
    try:
        op = int(op)
        match op:
            case 1:
                nombre = input("Introduzca el nombre del producto: ")
                cantidad = input("Cantidad: ")
                precio = input("Precio: ")
                try:
                    cantidad = int(cantidad)
                    precio = float(precio)
                    conexion.execute(
                        "INSERT INTO productos (nombre, cantidad, precio) VALUES (?, ?, ?)", (nombre, cantidad, precio)
                    )
                except ValueError:
                    print("Introduzca valores válidos para cantidad y precio")
                    continue
            case 0:
                print("Saliendo . . . ")
                break
            case _:
                print("Introduzca una opción válida.")
    except ValueError:
        print("Seleccione una opción válida. ")

conexion.commit()
for fila in conexion.execute("SELECT id, nombre, cantidad, precio FROM productos"):
    print(fila)

conexion.close()
