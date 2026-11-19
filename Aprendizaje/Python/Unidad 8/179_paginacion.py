paginas = {
    "/pedidos?pagina=1": {
        "items": [{"id": 101}, {"id": 102}],
        "next": "/pedidos?pagina=2",
    },
    "/pedidos?pagina=2": {
        "items": [{"id": 102}, {"id": 103}],
        "next": "/pedidos?pagina=3",
    },
    "/pedidos?pagina=3": {"items": [], "next": "/pedidos?pagina=4"},
    "/pedidos?pagina=4": {"items": [{"id": 104}], "next": None},
}

def obtener_pagina(ruta):
    return paginas[ruta]

def recorrer_pedidos(ruta_inicial):
    ids_vistos = set()
    resultado = []
    ruta_actual = ruta_inicial
    while ruta_actual is not None:
        datos_pagina = obtener_pagina(ruta_actual)
        for item in datos_pagina["items"]:
            id_pedido = item["id"]
            if id_pedido not in ids_vistos:
                ids_vistos.add(id_pedido)
                resultado.append(id_pedido)
        ruta_actual = datos_pagina["next"]
    return resultado



if __name__ == "__main__":
    print("Empezando en página 1: ", recorrer_pedidos("/pedidos?pagina=1"))
    print("Empezando en página 3: ", recorrer_pedidos("/pedidos?pagina=3"))
