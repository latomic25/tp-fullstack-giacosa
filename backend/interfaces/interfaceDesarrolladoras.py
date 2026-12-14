from abc import abstractmethod

from interfaces.interfaceManager import InterfaceManager


class InterfaceDesarrolladoras(InterfaceManager):
    @abstractmethod
    def listar(self, nombre=None): ...

    @abstractmethod
    def juegos(self, id: int): ...
