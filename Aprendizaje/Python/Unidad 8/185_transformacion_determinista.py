def transformar_filas(filas):
    limpias = []
    vistos = set()

    for fila in filas:
        fila_limpia = fila.copy()
        origen = fila_limpia.get("origen")
        fila_limpia["origen"] = (origen or "").strip().lower() or ""
        canal = fila_limpia.get("canal")
        fila_limpia["canal"] = (canal or "").strip().lower() or "sin_canal"
        pedido_id = fila_limpia.get("pedido_id")
        fila_limpia["pedido_id"] = (pedido_id or "").strip().upper() or ""
        producto_id = fila_limpia.get("producto_id")
        fila_limpia["producto_id"] = (producto_id or "").strip().upper() or ""
        cantidad = fila_limpia.get("cantidad")
        fila_limpia["cantidad"] = cantidad

        clave_unica = (
                fila_limpia.get("origen"),
                fila_limpia.get("pedido_id"),
                fila_limpia.get("canal"),
                fila_limpia.get("producto_id"),
                fila_limpia.get("cantidad")
            )
        if clave_unica not in vistos:
            vistos.add(clave_unica)
            limpias.append(fila_limpia)
    return limpias

if __name__ == "__main__":
    filas = [
        {"origen": " API_PEDIDOS ", "pedido_id": " p101 ", "canal": " WEB ", "producto_id": " a1 ", "cantidad": 2},
        {"origen": "api_pedidos", "pedido_id": "P101", "canal": "web", "producto_id": "A1", "cantidad": 2},
        {"origen": "api_pedidos", "pedido_id": "P101", "canal": None, "producto_id": "B2", "cantidad": 1},
        {"origen": "api_pedidos", "pedido_id": "P102", "producto_id": "C3", "cantidad": 4},
        {"origen": "api_pedidos", "pedido_id": "P101", "canal": "web", "producto_id": "A1", "cantidad": 3},
        {"origen": "api_pedidos", "pedido_id": "P101", "canal": "   ", "producto_id": "B2", "cantidad": 1},
    ]
    original = [fila.copy() for fila in filas]
    resultado = transformar_filas(filas)
    print(f"Total de filas obtenidas: {len(resultado)}")
    print("Resultado final estructurado: \n" )

    assert filas == original
    assert transformar_filas(filas) == resultado
    assert transformar_filas(resultado) == resultado

    for fila in resultado:
        print(fila)
