from pydantic import BaseModel, Field


class ConsolaCrear(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    fabricante: str = Field(min_length=2, max_length=100)
    año_lanzamiento: int = Field(ge=1970, le=2030)


class ConsolaActualizar(ConsolaCrear):
    pass


class Consola(ConsolaCrear):
    id: int


class ConsolaDeJuego(BaseModel):
    nombre: str
    fabricante: str
    año_lanzamiento: int
