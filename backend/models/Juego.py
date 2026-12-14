from typing import List, Literal

from pydantic import BaseModel, Field

from models.Consola import ConsolaDeJuego
from models.Genero import GeneroDeJuego

Clasificacion = Literal["E", "E10+", "T", "M"]


class JuegoCrear(BaseModel):
    titulo: str = Field(min_length=1, max_length=150)
    año_lanzamiento: int = Field(ge=1970, le=2030)
    clasificacion: Clasificacion
    desarrolladora_id: int
    consolas_ids: List[int] = Field(min_length=1)
    generos_ids: List[int] = Field(min_length=1)


class JuegoActualizar(JuegoCrear):
    pass


class Juego(JuegoCrear):
    id: int


class JuegoResumen(BaseModel):
    titulo: str
    año_lanzamiento: int
    clasificacion: str


class DesarrolladoraDeJuego(BaseModel):
    nombre: str
    pais: str


class JuegoFicha(JuegoResumen):
    desarrolladora: DesarrolladoraDeJuego
    consolas: List[ConsolaDeJuego]
    generos: List[GeneroDeJuego]
    ejemplares_disponibles: int
