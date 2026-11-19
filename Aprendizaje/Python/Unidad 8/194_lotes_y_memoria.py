from time import perf_counter
import tracemalloc

def sumar_completo(total):
    lista = list(range(total))
    return sum(lista)

def sumar_por_lotes(total, tamano_lote):
    acumulador = 0
    for inicio in range(0, total, tamano_lote):
        fin = min(inicio + tamano_lote, total)
        lote = list(range(inicio, fin))
        acumulador += sum(lote)
    return acumulador

if __name__ == "__main__":
    total = 200_000
    tamano_lote = 10_000

    tracemalloc.start()
    inicio_completo = perf_counter()
    resultado_completo = sumar_completo(total)
    segundos_completo = perf_counter() - inicio_completo
    _, pico_completo = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tracemalloc.start()
    inicio_lotes = perf_counter()
    resultado_lotes = sumar_por_lotes(total, tamano_lote)
    segundos_lotes = perf_counter() - inicio_lotes
    _, pico_lotes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print("--- Método Completo ---")
    print(f"Suma: {resultado_completo}")
    print(f"Segundos: {round(segundos_completo, 6)}")
    print(f"Pico en KB: {round(pico_completo / 1024, 2)}")

    print("\n--- Método por Lotes ---")
    print(f"Suma: {resultado_lotes}")
    print(f"Segundos: {round(segundos_lotes, 6)}")
    print(f"Pico en KB: {round(pico_lotes / 1024, 2)}")
