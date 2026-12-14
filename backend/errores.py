
class ErrorNegocio(Exception):
    codigo = 400

    def __init__(self, mensaje: str):
        super().__init__(mensaje)
        self.mensaje = mensaje


class NoEncontrado(ErrorNegocio):
    codigo = 404


class Conflicto(ErrorNegocio):
    codigo = 409


class DatoInvalido(ErrorNegocio):
    codigo = 422
