from datetime import date, timedelta

def calcular_inicio(marca_texto, dias):
    marca = date.fromisoformat(marca_texto)
    return marca - timedelta(days = dias)

def seleccionar_pedidos(pedidos, inicio):
    lista = []
    for pedido in pedidos:
        fecha = date.fromisoformat(pedido["fecha"])
        if fecha >= inicio:
            lista.append(pedido["pedido_id"])
    return lista

if __name__ == "__main__":
    pedidos = [
        {"pedido_id": "P201", "fecha": "2026-11-12"},
        {"pedido_id": "P202", "fecha": "2026-11-13"},
        {"pedido_id": "P203", "fecha": "2026-11-15"},
        {"pedido_id": "P204", "fecha": "2026-11-17"},
    ]
    inicio = calcular_inicio("2026-11-15", 2)
    pedidos_filtrados = seleccionar_pedidos(pedidos, inicio)
    print(pedidos_filtrados)
