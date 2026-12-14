from abc import ABC, abstractmethod


class InterfaceManager(ABC):

    @abstractmethod
    def crear(self, datos): ...

    @abstractmethod
    def obtener(self, id: int): ...

    @abstractmethod
    def actualizar(self, id: int, datos): ...

    @abstractmethod
    def eliminar(self, id: int): ...
