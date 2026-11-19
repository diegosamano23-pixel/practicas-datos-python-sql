from time import perf_counter
import tracemalloc

tracemalloc.start()
inicio = perf_counter()
datos = list(range(5000))
segundos = perf_counter() - inicio
memoria_actual, memoria_pico = tracemalloc.get_traced_memory()
tracemalloc.stop()

print("Registros:", len(datos))
print("Segundos:", round(segundos, 6))
print("Pico en KB:", round(memoria_pico / 1024, 2))
