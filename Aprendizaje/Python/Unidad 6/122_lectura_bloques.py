from time import perf_counter
import pandas as pd

try:
    inicio = perf_counter()
    importe_sum = 0
    cant_registros = 0
    memoria = 0
    for i, bloque in enumerate(pd.read_csv("121_ventas_revisadas.csv", chunksize=3), start= 1):
        print(f"Bloque No. {i}\n", bloque)
        print(f"Contiene {bloque['importe'].count()} filas")
        memoria2 = bloque.memory_usage(deep=True).sum()
        if memoria2 >= memoria:
            memoria = memoria2
        print("Memoria estimada (bytes): ",
              memoria2)
        importe_sum += bloque['importe_revisado'].sum()
        cant_registros += bloque['importe_revisado'].count()
    duracion = perf_counter()-inicio
    print("Importe revisado total: $", importe_sum)
    print("Cantidad de registros: ", cant_registros)
    print("Cantidad de bloques: ", i)
    print("Media global: ", importe_sum/cant_registros)
    print("Mayor estimacion de memoria de un bloque (bytes): ", memoria)
    print("Duración en segundos: ", duracion)

except FileNotFoundError:
    print("No se encontró el archivo.")
