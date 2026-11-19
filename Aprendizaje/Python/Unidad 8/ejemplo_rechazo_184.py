class ErrorValidacion(ValueError):
    def __init__(self, codigo, campo, mensaje):
        super().__init__(mensaje)
        self.codigo = codigo
        self.campo = campo


def validar_fecha(registro):
    if "fecha" not in registro:
        raise ErrorValidacion("CAMPO_AUSENTE", "fecha", "Falta la fecha")


try:
    validar_fecha({"cliente": "Ana"})
except ErrorValidacion as error:
    print(error.codigo, error.campo, str(error))
