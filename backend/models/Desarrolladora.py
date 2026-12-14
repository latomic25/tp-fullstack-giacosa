from pydantic import BaseModel, Field


class DesarrolladoraCrear(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    pais: str = Field(min_length=2, max_length=60)


class DesarrolladoraActualizar(DesarrolladoraCrear):
    pass


class Desarrolladora(DesarrolladoraCrear):
    id: int
