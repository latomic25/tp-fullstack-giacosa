from abc import abstractmethod

from interfaces.interfaceManager import InterfaceManager


class InterfacePrestamos(InterfaceManager):
    @abstractmethod
    def listar(self, socio_id=None, ejemplar_id=None, estado=None): ...

    @abstractmethod
    def devolver(self, id: int): ...

    @abstractmethod
    def vencidos(self): ...
