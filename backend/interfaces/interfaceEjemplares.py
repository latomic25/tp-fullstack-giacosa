from abc import abstractmethod

from interfaces.interfaceManager import InterfaceManager


class InterfaceEjemplares(InterfaceManager):
    @abstractmethod
    def listar(self, juego_id=None, consola_id=None, estado=None, disponible=None): ...
