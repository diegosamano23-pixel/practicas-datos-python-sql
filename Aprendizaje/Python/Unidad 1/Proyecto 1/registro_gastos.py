import math
n = 1
while n == 1:
    try:
        with open("gastos.txt", "r") as archivo:
            c = archivo.readlines()
    except FileNotFoundError:
        c = []
    print("1.- Agregar gasto: #", len(c)+1)
    print("2.- Ver gastos")
    print("3.- Ver total")
    print("4.- Salir")
    try:
        op = int(input("Ingrese una opción: "))
        match op:
            case 1:
                try:
                    nom = input("Ingrese el nombre del gasto: ")
                    if nom.strip(" ") == "":
                        raise ValueError("El nombre del gasto no puede estar vacío.")
                    monto = input("Ingrese el monto del gasto: ")
                    try:
                        monto = float(monto)
                    except ValueError:
                        raise ValueError("El monto debe ser un número.")
                    if monto <= 0:
                        raise ValueError("El monto debe ser mayor que cero.")
                    elif math.isnan(monto):
                        raise ValueError("El monto no puede ser NaN.")
                    elif monto == float("inf") or monto == float("-inf"):
                        raise ValueError("El monto no puede ser infinito.")

                    gasto = {"nombre": nom, "monto": monto}
                    with open("gastos.txt", "a") as archivo:
                        archivo.write(gasto["nombre"] + " - " + str(gasto["monto"]) + "\n")
                except ValueError as e:
                    print(f"Error: {e}")
            case 2:
                try:
                    with open("gastos.txt", "r") as archivo:
                        print(archivo.read())
                except FileNotFoundError:
                    print("No hay gastos registrados.")
            case 3:
                try:
                    with open("gastos.txt", "r") as archivo:
                        gastos = archivo.readlines()
                        total = sum(float(gasto.split(" - ")[-1]) for gasto in gastos)
                        print(f"Total de gastos: {total}")
                except FileNotFoundError:
                    print("Total gastos: 0")
            case 4:
                print("Saliendo del programa...")
                n = 0
            case _:
                print("Opción inválida. Intente nuevamente.")
    except ValueError:
        print("Error: Ingrese una opción válida.")
        n = 1
