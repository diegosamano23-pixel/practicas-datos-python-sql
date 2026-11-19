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

def adaptar_fila(fila):
    """
    Política de cambio de esquema:
    - Extrae únicamente los cinco campos de destino esperados: origen, pedido_id, canal, producto_id y cantidad.
    - Si el campo 'canal' no está presente, se le asigna por defecto el valor "sin_canal". Si viene nulo/None el validador lo rechaza.
    - Detecta y separa cualquier campo adicional (extras) que no pertenezca al esquema base de destino.
    - Aplica la validación estructural sobre la fila adaptada.
    """
    campos_destino = ("origen", "pedido_id", "canal", "producto_id", "cantidad")
    extras = [campo for campo in fila if campo not in campos_destino]
    lista = {campo: fila[campo] for campo in campos_destino if campo in fila}
    if "canal" not in lista:
        lista["canal"] = "sin_canal"
    validar_fila(lista)

    return lista, extras

if __name__ == "__main__":
    base = {
        "origen": "api_pedidos",
        "pedido_id": "P101",
        "canal": "web",
        "producto_id": "A1",
        "cantidad": 2,
    }
    casos = [
        ("Fila válida original", base),
        ("moneda = 'MXN'", {**base, "moneda": "MXN"}),
        ("Falta canal", {k: v for k, v in base.items() if k != "canal"}),
        ("Falta cantidad", {k: v for k, v in base.items() if k != "cantidad"}),
        ("cantidad = '2'", {**base, "cantidad": "2"}),
    ]

    print("----- Pruebas de adaptación y validación d esquema -----")

    for descripcion, datos_entrada in casos:
        print(f"\nCaso: [{descripcion}]")
        entrada_original_copia = datos_entrada.copy()

        try:
            fila_lista, extras = adaptar_fila(datos_entrada)
            print(f"  -> Fila lista para cargar: {fila_lista}")
            print(f"  -> Extras detectados: {extras}")
            if "moneda" in entrada_original_copia:
                assert datos_entrada == entrada_original_copia
                assert set(fila_lista) == set(base)
                print(f"  -> [Comprobación 'moneda' exitosa: la entrada conserva el campo y el destino tiene {len(fila_lista)} claves]")
        except ErrorValidacion as e:
            print(f"  -> Error capturado [{e.codigo}] en el campo '{e.campo}': {e}")
