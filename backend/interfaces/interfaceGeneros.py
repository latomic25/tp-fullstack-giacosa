from abc import abstractmethod

from interfaces.interfaceManager import InterfaceManager


class InterfaceGeneros(InterfaceManager):
    @abstractmethod
    def listar(self, nombre=None): ...

    @abstractmethod
    def juegos(self, id: int): ...
