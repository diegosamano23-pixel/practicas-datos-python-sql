import csv
import os
import glob
import pandas as pd

encabezados = ["producto", "categoria", "cantidad", "precio"]
op = 0


while op == 0:
    totales = {}
    op_2 = 0
    op_3 = 0
    i = 0
    j = 0
    print("1. Agregar archivo .CSV")
    print("2. Consultar/modificar archivo .CSV")
    print("3. Salir")
    try:
        op = int(input("Ingrese la opción: "))
    except ValueError:
        print("Opción inválida. Pruebe nuevamente")
        op = 0
        continue

    match op:
        case 1:
            nom_a = input("Elija el nombre del archivo nuevo: ")
            if os.path.exists(f"{nom_a}.csv"):
                print(f"El archivo {nom_a}.csv ya existe. No se realizó ninguna acción")
                op = 0
            else:
                with open(f"{nom_a}.csv", mode="a", newline="", encoding="utf-8") as archivo:
                    escritor = csv.writer(archivo)
                    escritor.writerow(encabezados)
                while op_2 == 0:
                    with open(f"{nom_a}.csv", "r") as archivo:
                        c = archivo.readlines()
                    print(f"Ingrese los datos del producto #{len(c)}")
                    print("-----------------")
                    nom_prod = input("Nombre del producto: ")
                    cat_prod = input("Categoría del producto: ")
                    cant_prod = input("Cantidad del producto: ")
                    p_prod = input("Precio producto: ")

                    datos = {"producto": nom_prod, "categoria": cat_prod, "cantidad": cant_prod, "precio": p_prod}
                    with open(f"{nom_a}.csv", mode= "a", newline="", encoding="utf-8") as archivo:
                        escritor = csv.DictWriter(archivo, fieldnames=encabezados)
                        escritor.writerow(datos)
                    print("-----------------")
                    print("[1] Agregar otro producto")
                    print("[2] Salir de este menu")
                    op_3 = 0
                    while op_3 == 0:
                        try:
                            op_2 = int(input("Ingrese la opción: "))
                            if op_2 < 1 or op_2 > 2:
                                print("Opción inválida, ingrese una opción válida")
                            elif op_2 == 1:
                                op_2 = 0
                                op_3 = 1
                            else:
                                op_3 = 1
                                op = 0
                        except ValueError:
                            print("Opción inválida, ingrese una opción válida")
                            op_3 = 0
                op = 0
        case 2:
            archivos = glob.glob("*.csv")
            if archivos:
                print("Archivos encontrados")
                print("--------------------\n")
                for indice, archivo in enumerate(archivos, start=1):
                    print(f"{indice}.- {archivo}")

                while op_2 == 0:
                    try:
                        op_2 = int(input("\n Seleccione el archivo a trabajar: "))
                        if 1 <= op_2 <= len(archivos):
                            archivo_seleccionado = archivos[op_2-1]
                            print(f"Has seleccionado el archivo: {archivo_seleccionado}")
                        else:
                            op_2 = 0
                    except ValueError:
                        print("Seleccione una opción válida. Sólo números enteros dentro del rango de la lista")
                        op_2 = 0
                print("Opciones a hacer con el archivo seleccionado: ")
                print("[1] Agregar producto")
                print("[2] Eliminar producto/línea")
                print("[3] Modificar producto/línea")
                print("[4] Generar reporte del archivo")
                op_2 = 0
                while op_2 == 0:
                    try:
                        op_2 = int(input("\n Seleccione la opción requerida: "))
                        if 1<= op_2 <= 4:
                            op_2 = op_2
                        else:
                            print("Seleccione una opción válida dentro del rango [1 - 4]")
                            op_2 = 0
                    except ValueError:
                        print("Seleccione una opción válida. Sólo números enteros dentro del rango de la lista")
                match op_2:
                    case 1:
                        while op_3 == 0:
                            try:
                                with open(f"{archivo_seleccionado}", "r", newline="", encoding="utf-8") as archivo:
                                    c = archivo.readlines()
                            except FileNotFoundError:
                                c = []
                            with open(f"{archivo_seleccionado}", "a" ,newline="", encoding="utf-8") as archivo:
                                print(f"Ingrese los datos del producto #{len(c)}")
                                print("-----------------")
                                nom_prod = input("Nombre del producto: ")
                                cat_prod = input("Categoría del producto: ")
                                cant_prod = input("Cantidad del producto: ")
                                p_prod = input("Precio producto: ")
                                datos = {"producto": nom_prod, "categoria": cat_prod, "cantidad": cant_prod, "precio": p_prod}
                                escritor = csv.DictWriter(archivo, fieldnames=encabezados)
                                escritor.writerow(datos)
                            op = 1
                            while op == 1:
                                try:
                                    op_3 = int(input("¿Desea agregar otro producto? \n [1] Sí \n [2] No \n Opción: "))
                                    if op_3 == 1:
                                        op_3 = 0
                                        op = 0
                                    elif op_3 == 2:
                                        op_3 = op_3
                                        op = 0
                                    else:
                                        print("Ingrese una opción dentro del rango [1-2]")
                                except ValueError:
                                    print("Ingrese una opción válida.")
                                    op = 1
                    case 2:
                        with open(f"{archivo_seleccionado}", newline="", encoding="utf-8") as archivo:
                            lector = csv.DictReader(archivo)
                            indice = 0
                            for producto in lector:
                                indice += 1
                                print(f"{indice}.- Producto: {producto['producto']}, Categoría: {producto['categoria']}, Cantidad: {producto['cantidad']}, Precio: {producto['precio']}")
                        print("\n-------------------")
                        print("¿Qué fila desea eliminar?")
                        print("Digite 0 para cancelar acción")
                        op_2 = 0
                        while op_2 == 0:
                            try:
                                op_2 = int(input("\nIngrese la opción: "))
                                if op_2 == 0:
                                    print("Cancelando acción. . .")
                                    break
                                elif 0 < op_2 <= indice:
                                    df = pd.read_csv(archivo_seleccionado)
                                    df = df.drop(index=op_2-1)
                                    df.to_csv(archivo_seleccionado,index=False)
                                else:
                                    print("Ingrese una opción válida dentro del rango.")

                            except ValueError:
                                print("Ingrese una opción válida. Un número tipo entero dentro del rango")

                    case 3:
                        with open(f"{archivo_seleccionado}", newline="", encoding="utf-8") as archivo:
                            lector = csv.DictReader(archivo)
                            indice = 0
                            for producto in lector:
                                indice += 1
                                print(f"{indice}.- Producto: {producto['producto']}, Categoría: {producto['categoria']}, Cantidad: {producto['cantidad']}, Precio: {producto['precio']}")

                        print("\n-------------------")
                        print("¿Qué fila desea modificar?")
                        print("Digite 0 para cancelar acción")
                        while True:
                            try:
                                op_2 = int(input("\nIngrese la opción: "))
                                if op_2 == 0:
                                    print("Cancelando acción. . .")
                                    break
                                elif 0 < op_2 <= indice:
                                    print(f"Modificando la fila #{op_2}")
                                    df = pd.read_csv(archivo_seleccionado)
                                    for columna in df.columns:
                                        valor_actual = df.at[op_2-1, columna]
                                        if columna == 'cantidad':
                                            while True:
                                                texto = input(f"- {columna} [{valor_actual}]").strip()
                                                if texto == "":
                                                    nuevo_valor = valor_actual
                                                    break
                                                try:
                                                    cantidad = int(texto)
                                                except ValueError:
                                                    print("La cantidad debe de ser un número entero positivo.")
                                                    continue
                                                if cantidad <= 0:
                                                    print("La cantidad debe ser mayor que cero.")
                                                    continue
                                                nuevo_valor = cantidad
                                                break
                                        elif columna == 'precio':
                                            df['precio'] = df['precio'].astype(float)
                                            while True:
                                                texto = input(f"- {columna} [{valor_actual}]").strip()
                                                if texto == "":
                                                    nuevo_valor = valor_actual
                                                    break
                                                try:
                                                    precio = float(texto)
                                                except ValueError:
                                                    print("El precio debe de ser una cantidad positiva")
                                                    continue
                                                if precio <= 0:
                                                    print("El precio debe de ser mayor que cero.")
                                                    continue
                                                nuevo_valor = precio
                                                break
                                        else:
                                            nuevo_valor = input(f"- {columna} [{valor_actual}]: ").strip()
                                        if nuevo_valor != "":
                                            df.at[op_2-1, columna] = nuevo_valor

                                    df.to_csv(archivo_seleccionado, index=False)
                                    print("Fila modificada y archivo CSV actualizado con éxito")
                                else:
                                    print("Ingrese una opción válida dentro del rango.")
                                break
                            except ValueError:
                                print("Ingrese una opción válida. Un número tipo entero dentro del rango")
                                continue
                    case 4:
                        with open(f"{archivo_seleccionado}", newline="", encoding="utf-8") as archivo:
                            lector = csv.DictReader(archivo)
                            for producto in lector:
                                try:
                                    cantidad_producto = int(producto['cantidad'])
                                except ValueError:
                                    j += 1
                                    continue
                                try:
                                    precio_producto = float(producto['precio'])
                                except ValueError:
                                    j += 1
                                    continue
                                if cantidad_producto <= 0 or precio_producto <= 0:
                                    j += 1
                                    continue
                                categoria = producto['categoria']
                                totales[categoria] = totales.get(categoria, 0) + (cantidad_producto * precio_producto)
                                i += 1
                        with open(f"{archivo_seleccionado}", "r", encoding="utf-8") as archivo:
                            lector = csv.DictReader(archivo)
                            for producto in lector:
                                try:
                                    cantidad_producto = int(producto['cantidad'])
                                    precio_producto = float(producto['precio'])
                                    if cantidad_producto <= 0 or precio_producto <= 0:
                                        print(f"Producto: {producto['producto']} contiene datos inválidos. ")
                                    else:
                                        print(f"Producto: {producto['producto']}, Categoría: {producto['categoria']}, Cantidad: {producto['cantidad']}, Precio: {producto['precio']}, Importe: {precio_producto*cantidad_producto}")
                                except ValueError:
                                    print(f"Producto: {producto['producto']} contiene datos inválidos. ")

                        with open("reporte_ventas.txt", "w", encoding="utf-8") as reporte:
                            reporte.write("Resumen de Categorías\n")
                            reporte.write("---------------------\n")
                            for categoria, total in totales.items():
                                reporte.write(f"{categoria}: {total}\n")
                            reporte.write("Total general de ventas: {}\n".format(sum(totales.values())))
                            reporte.write(f"Conteo de filas válidas: {i}\n")
                            reporte.write(f"Conteo de filas inválidas: {j}\n")
                        with open("reporte_ventas.txt", "r", encoding="utf-8") as reporte:
                            print(reporte.read())
                    case _:
                        print("Seleccione una opción válida")
            else:
                print("No se encontraron archivos .csv")

            op = 0
        case 3:
            print("Saliendo del programa. . .")
            op = 3
        case _:
            print("Opción inválida. Pruebe nuevamente")
            op = 0
