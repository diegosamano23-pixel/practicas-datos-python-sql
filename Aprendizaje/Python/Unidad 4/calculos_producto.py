def calcular_totales(productos):
    s = 0
    total_importe = 0
    for producto in productos:
        total_importe += producto['cantidad']*producto['precio']
        s += 1
    return total_importe, s
