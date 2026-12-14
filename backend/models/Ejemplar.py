from typing import Literal

from pydantic import BaseModel

Estado = Literal["nuevo", "bueno", "regular", "malo"]


class EjemplarCrear(BaseModel):
    juego_id: int
    consola_id: int
    estado: Estado


class EjemplarActualizar(BaseModel):
    estado: Estado


class Ejemplar(EjemplarCrear):
    id: int
    disponible: bool
    titulo: str
    consola: str


class EjemplarDeJuego(BaseModel):
    id: int
    consola: str
    estado: str
    disponible: bool
