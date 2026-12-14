from abc import abstractmethod

from interfaces.interfaceManager import InterfaceManager


class InterfaceSocios(InterfaceManager):
    @abstractmethod
    def listar(self, nombre=None, activo=None): ...

    @abstractmethod
    def historial(self, id: int): ...
