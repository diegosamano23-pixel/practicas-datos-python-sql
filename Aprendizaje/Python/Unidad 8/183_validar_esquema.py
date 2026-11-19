def validar_fila(fila):
    campos_requeridos = ["origen", "pedido_id", "canal", "producto_id", "cantidad"]

    for campo in campos_requeridos:
        if campo not in fila:
            raise ValueError(f"Falta el campo obligatorio: {campo}")

    campos_texto = ["origen", "pedido_id", "canal", "producto_id"]
    for campo in campos_texto:
        valor = fila[campo]
        if not isinstance(valor, str):
            raise ValueError(f"El campo '{campo}' debe de ser tipo texto")
        if not valor.strip():
            raise ValueError(f"El campo '{campo}' no puede estar vacio")
    cantidad = fila["cantidad"]

    if type(cantidad) is not int:
        raise ValueError(f"El campo 'cantidad' debe de ser un número entero")

    if cantidad <= 0:
        raise ValueError(f"La cantidad debe ser mayor que cero")

    return fila

if __name__ == "__main__":
    fila_valida = {
        "origen": "api_pedidos",
        "pedido_id": "P101",
        "canal": "web",
        "producto_id": "A1",
        "cantidad": 2,
    }

    casos = [
        ("Fila original", fila_valida.copy()),
        ("Falta producto_id", {k: v for k, v in fila_valida.items() if k != "producto_id"}),
        ("canal = ' '", {**fila_valida, "canal": "   "}),
        ("cantidad = '2'", {**fila_valida, "cantidad": "2"}),
        ("cantidad = True", {**fila_valida, "cantidad": True}),
        ("cantidad = 0", {**fila_valida, "cantidad": 0}),
    ]

    print("--- Ejecutando pruebas de validación ---")
    for descripcion, datos in casos:
        try:
            validar_fila(datos)
            print(f"[{descripcion}] -> Fila validada con éxito")
        except ValueError as e:
            print(f"[{descripcion}] -> Error: {e}")
