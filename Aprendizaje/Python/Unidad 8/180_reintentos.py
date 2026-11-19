from time import sleep
from urllib.error import HTTPError


def solicitar_simulada(estados):
    estado = next(estados)
    if estado == 200:
        return {"pedidos": [101]}
    raise HTTPError("https://ejemplo.invalid/pedidos", estado, "Simulado", None, None)

def consultar_con_reintentos(estados, esperar = sleep):
    max_intentos = 3

    for intento in range(1, max_intentos+1):
        try:
            return solicitar_simulada(estados)
        except HTTPError as error:
            if error.code == 503 and intento < max_intentos:
                segundos = 2 ** (intento - 1)
                esperar(segundos)
            else:
                raise

if __name__ == "__main__":
    pausas = []
    estados = iter([200])
    resultado = consultar_con_reintentos(estados, esperar=pausas.append)
    print("Prueba 1 resultado: ", resultado, "| Pausas: ", pausas)

    pausas = []
    estados = iter([503, 503, 200])
    resultado = consultar_con_reintentos(estados, esperar=pausas.append)
    print("Prueba 2 resultado: ", resultado, "| Pausas: ", pausas)

    pausas = []
    estados = iter([400, 200])
    try:
        consultar_con_reintentos(estados, esperar=pausas.append)
    except HTTPError as e:
     print("Prueba 3 resultado: ", e.code, "| Pausas: ", pausas)

    pausas = []
    estados = iter([503, 503, 503, 200])
    try:
        consultar_con_reintentos(estados, esperar=pausas.append)
    except HTTPError as e:
        print("Prueba 4 resultado: ", e.code, "| Pausas: ", pausas)
