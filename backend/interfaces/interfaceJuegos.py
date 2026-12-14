from abc import abstractmethod

from interfaces.interfaceManager import InterfaceManager


class InterfaceJuegos(InterfaceManager):
    @abstractmethod
    def listar(self, titulo=None, genero_id=None, consola_id=None, desarrolladora_id=None,
               año_desde=None, año_hasta=None, clasificacion=None): ...

    @abstractmethod
    def consolas(self, id: int): ...

    @abstractmethod
    def generos(self, id: int): ...

    @abstractmethod
    def ejemplares(self, id: int): ...

    @abstractmethod
    def ficha(self, id: int): ...
