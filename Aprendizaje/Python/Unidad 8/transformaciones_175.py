
def normalizar_codigo(codigo: str) -> str:
    codigo_limpio = codigo.strip().upper()
    if codigo_limpio is None or not codigo_limpio:
        raise ValueError("Se introdujo un código vacío")
    return codigo_limpio
