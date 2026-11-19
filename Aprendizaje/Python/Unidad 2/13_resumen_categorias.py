
import csv

i = 0
j = 0
totales = {}

with open("ventas_con_errores.csv", newline="", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    for producto in lector:
        try:
            cantidad_producto = int(producto['cantidad'])
        except ValueError:
            j += 1
            continue
        try:
            precio_producto = float(producto['precio_unitario'])
        except ValueError:
            j += 1
            continue
        if cantidad_producto <= 0 or precio_producto <= 0:
            j += 1
            continue
        categoria = producto['categoria']
        totales[categoria] = totales.get(categoria, 0) + (cantidad_producto * precio_producto)
        i += 1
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
