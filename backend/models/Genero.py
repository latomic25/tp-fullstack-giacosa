from pydantic import BaseModel, Field


class GeneroCrear(BaseModel):
    nombre: str = Field(min_length=2, max_length=60)


class GeneroActualizar(GeneroCrear):
    pass


class Genero(GeneroCrear):
    id: int


class GeneroDeJuego(BaseModel):
    nombre: str
