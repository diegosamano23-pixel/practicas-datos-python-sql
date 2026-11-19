class ErrorValidacion(ValueError):
    def __init__(self, codigo, campo, mensaje):
        super().__init__(mensaje)
        self.codigo = codigo
        self.campo = campo

def validar_fila(fila):
    campos_requeridos = ["origen", "pedido_id", "canal", "producto_id", "cantidad"]

    for campo in campos_requeridos:
        if campo not in fila:
            raise ErrorValidacion("CAMPO_AUSENTE", campo, f"Falta el campo obligatorio: {campo}")

    campos_texto = ["origen", "pedido_id", "canal", "producto_id"]
    for campo in campos_texto:
        valor = fila[campo]
        if not isinstance(valor, str):
            raise ErrorValidacion("TIPO_INVALIDO", campo, f"El campo {campo} debe ser tipo texto" )
        if not valor.strip():
            raise ErrorValidacion("TEXTO_VACIO", campo, f"El campo '{campo}' no puede estar vacío")
    cantidad = fila["cantidad"]

    if type(cantidad) is not int:
        raise ErrorValidacion("TIPO_INVALIDO", "cantidad", "El campo 'cantidad' debe ser un número entero")

    if cantidad <= 0:
        raise ErrorValidacion("CANTIDAD_NO_POSITIVA", "cantidad", "La cantidad debe ser mayor que cero")

    return fila

def separar_filas(filas):
    aceptadas = []
    rechazadas = []

    for fila in filas:
        try:
            fila_validada = validar_fila(fila)
            aceptadas.append(fila_validada)
        except ErrorValidacion as e:
            rechazadas.append({
                "fila": fila.copy(),
                "codigo": e.codigo,
                "campo": e.campo,
                "motivo": str(e)
            })

    assert len(aceptadas) + len(rechazadas) == len(filas), "Error en la reconciliación de conteos"

    return aceptadas, rechazadas

if __name__ == "__main__":
    fila_valida = {
        "origen": "api_pedidos",
        "pedido_id": "P101",
        "canal": "web",
        "producto_id": "A1",
        "cantidad": 2,
    }
    casos = [
        ("Falta producto_id", {k: v for k, v in fila_valida.items() if k != "producto_id"}),
        ("canal = ' '", {**fila_valida, "canal": "   "}),
        ("cantidad = '2'", {**fila_valida, "cantidad": "2"}),
        ("cantidad = True", {**fila_valida, "cantidad": True}),
        ("cantidad = 0", {**fila_valida, "cantidad": 0}),
        ("Fila original (válida)", fila_valida.copy()),
    ]
    filas = [fila for descripcion, fila in casos]
    aceptadas, rechazadas = separar_filas(filas)

    print(f"Total recibidas: {len(casos)}")
    print(f"Total aceptadas: {len(aceptadas)}")
    print(f"Total rechazadas: {len(rechazadas)}")
    print("-" * 40)

    print("Detalle de rechazos:")
    for r in rechazadas:
        print(f" - Código: {r['codigo']} | Campo: {r['campo']} | Motivo: {r['motivo']}")
