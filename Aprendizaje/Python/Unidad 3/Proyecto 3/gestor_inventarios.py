import sqlite3
import glob
bd = None

archivos = glob.glob("*.db")
if archivos:
    while(True):
        print("0.- Agregar nueva base de datos")
        for indice, archivo in enumerate(archivos, start=1):
            print(f"{indice}.- {archivo}")
        print("----------------------------------------")
        while(True):
            op0 = input("Seleccione la base de datos a trabajar: ")
            print("------------------------------------------")
            try:
                op0 = int(op0)
                if 1 <= op0 <= len(archivos):
                    bd = archivos[op0-1]
                    break
                elif op0 == 0:
                    bd = input("Ingrese la nueva base de datos a trabajar (No agregar .db, solo nombre): ")
                    bd = f"{bd}.db"
                    print("-----------------------------")
                    break
                else:
                    print("Ingrese una opción válida")
            except ValueError:
                print("Ingrese una opción válida")
        if bd:
            break
else:
    print("No se encontraron bases de datos")
    print("---------------------------------")
    while(True):
        op = input("¿Desea agregar una base de datos? s/n :")
        if op == "s":
            bd = input("Ingrese la nueva base de datos a trabajar (No agregar .db, solo nombre): ")
            bd = f"{bd}.db"
            print("-------------------------------------")
            break
        elif op == "n":
            print("Saliendo del programa. . . ")
            break
        else:
            print("Digite una opción válida (s/n)")
            print("------------------------------")

if bd:
    print(f"Trabajando con la base de datos: {bd}")
    conexion = sqlite3.connect(bd)
    conexion.execute(
        "CREATE TABLE IF NOT EXISTS productos (id INTEGER PRIMARY KEY, nombre TEXT, categoria TEXT, cantidad INT, precio FLOAT, importe FLOAT )"
    )
    while(True):
        print("-------------------------------------")
        print("(1) Introducir nuevo producto")
        print("(2) Actualizar producto")
        print("(3) Eliminar producto")
        print("(4) Consultar valor total de base de datos")
        print("(5) Consultar producto")
        print("(6) Salir del programa")
        print("-------------------------------------")
        lista = conexion.execute(
            "SELECT id, nombre, categoria, cantidad, precio, importe FROM productos"
        ).fetchall()
        if lista == []:
            print("Base de datos aun sin valores.")
        else:
            print(lista)
        while(True):
            op = input("Seleccione la opción: ")
            try:
                op = int(op)
                if 0 < op < 7:
                    break
                else:
                    print("Seleccione una opción válida. ")
            except ValueError:
                print("Seleccione una opción válida. ")
        match op:
            case 1:
                print("--------------------------------")
                print("Introduciendo nuevo producto")
                nombre = input("Introduzca el nombre: ")
                categoria = input("Introduzca la categoria: ")
                while(True):
                    cantidad = input("Introduzca la cantidad: ")
                    try:
                        cantidad = int(cantidad)
                        if cantidad < 0:
                            print("Introduzca una cantidad igual o mayor a 0.")
                        else:
                            break
                    except ValueError:
                        print("Introduzca una cantidad válida.")
                while(True):
                    precio = input("Introduzca el precio: ")
                    try:
                        precio = float(precio)
                        if precio <= 0:
                            print("Introduzca un precio mayor a 0")
                        else:
                            break
                    except ValueError:
                        print("Introduzca un precio válido. ")
                importe = cantidad * precio
                conexion.execute(
                    "INSERT INTO productos (nombre, categoria, cantidad, precio, importe) VALUES (?, ?, ?, ?, ?)",
                    (nombre, categoria, cantidad, precio, importe)
                )
                conexion.commit()
            case 2:
                while(True):
                    id = input("Introduzca el id del producto a actualizar: ")
                    try:
                        id = int(id)
                        fila = conexion.execute(
                            "SELECT id, nombre, categoria, cantidad, precio, importe FROM productos WHERE id = ?", (id,)
                        ).fetchall()
                        if fila == []:
                            print(f"No existe el producto con el id: {id}")
                        else:
                            print("-------------------------")
                            print(fila)
                            print("-------------------------")
                            break
                    except ValueError:
                        print("Introduzca un id válido.")
                        print("-------------------------")
                nombre = input(f"Introduce el nombre [{fila[0][1]}]: ")
                if nombre == "":
                    nombre = fila[0][1]
                categoria = input(f"Introduce la categoría [{fila[0][2]}]: ")
                if categoria == "":
                    categoria = fila[0][2]
                while(True):
                    cantidad = input(f"Introduzca la cantidad [{fila[0][3]}]: ")
                    try:
                        if cantidad == "":
                            cantidad = fila[0][3]
                            break
                        else:
                            cantidad = int(cantidad)
                            if cantidad < 0:
                                print("Introduzca una cantidad igual o mayor a 0.")
                            else:
                                break
                    except ValueError:
                        print("Introduzca una cantidad válida.")
                while(True):
                    precio = input(f"Introduzca el precio [{fila[0][4]}]: ")
                    if precio == "":
                        precio = fila[0][4]
                        break
                    else:
                        try:
                            precio = float(precio)
                            if precio <= 0:
                                print("Introduzca un precio mayor a 0")
                            else:
                                break
                        except ValueError:
                            print("Introduzca un precio válido. ")
                importe = cantidad * precio
                cursor = conexion.execute(
                    "UPDATE productos SET nombre = ?, categoria = ?, cantidad = ?, precio = ?, importe = ? WHERE id = ?",
                    (nombre, categoria, cantidad, precio, importe, id)
                )
                if cursor.rowcount == 0:
                    print("Ocurrió un error...")
                else:
                    print("Producto actualizado exitosamente!")
                    fila = conexion.execute(
                        "SELECT id, nombre, categoria, cantidad, precio, importe FROM productos WHERE id = ?", (id,)
                    ).fetchall()
                    print(fila)
                    conexion.commit()
            case 3:
                while(True):
                    id = input("Seleccione el id del producto a eliminar: ")
                    try:
                        id = int(id)
                        if id <= 0:
                            print("Seleccione un id válido. ")
                        else:
                            break
                    except ValueError:
                        print("Seleccione un id válido. ")
                fila = conexion.execute(
                    "SELECT id, nombre, categoria, cantidad, precio, importe FROM productos WHERE id = ?", (id,)
                ).fetchall()
                if fila == []:
                    print(f"No se encontró un producto con el id: {id}")
                else:
                    while(True):
                        print(fila)
                        op = input("¿Confirma que quiere eliminar el producto seleccionado? s/n: ")
                        if op == "s":
                            print("Eliminando producto...")
                            conexion.execute(
                                "DELETE FROM productos WHERE id = ?", (id,)
                            )
                            conexion.commit()
                            break
                        elif op == "n":
                            print("Cancelando...")
                            break
                        else:
                            print("Seleccione una opción válida")
            case 4:

                lista = conexion.execute(
                    "SELECT id, nombre, categoria, cantidad, precio, importe FROM productos"
                ).fetchall()
                if not lista:
                    print("La base de datos no contiene productos")
                else:
                    s = 0
                    for producto in lista:
                        s += producto[5]
                    print(lista)
                    print("---------------------")
                    print(f"Valor total de la base de datos: {s}")
                    print("---------------------")
            case 5:
                while(True):
                    id = input("Introduzca el id del producto a consultar: ")
                    try:
                        id = int(id)
                        fila = conexion.execute(
                            "SELECT id, nombre, categoria, cantidad, precio, importe FROM productos WHERE id = ?", (id,)
                        ).fetchall()
                        if fila == []:
                            print(f"No existe el producto con el id: {id}")
                            op = input("¿Desea regresar al menu secundario? s/n: ")
                            if op == "s":
                                break
                            elif op == "n":
                                continue
                            else:
                                print("Seleccione una opción válida")
                        else:
                            print("-------------------------")
                            print(fila)
                            print("-------------------------")
                            break
                    except ValueError:
                        print("Ingrese un id válido.")
                        op = input("¿Desea regresar al menu secundario? s/n: ")
                        if op == "s":
                            break
                        elif op == "n":
                            continue
                        else:
                            print("Seleccione una opción válida")
            case 6:
                conexion.close()
                break
