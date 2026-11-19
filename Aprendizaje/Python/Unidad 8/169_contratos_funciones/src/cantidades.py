
def convertir_cantidad(texto: str) -> int:
    """Recibe texto, devuelve un entero mayor o igual a cero y lanza ValueError para texto inválido o cantidaddes negativas"""
    try:
        num = int(texto)
        if num < 0:
            raise ValueError("Los datos deben de ser números enteros igual o mayores a 0. ")
        return num
    except ValueError:
        raise ValueError("Los datos deben de ser números enteros igual o mayores a 0")
