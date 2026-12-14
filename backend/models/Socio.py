from pydantic import BaseModel, EmailStr, Field


class SocioCrear(BaseModel):
    nombre: str = Field(min_length=2, max_length=60)
    apellido: str = Field(min_length=2, max_length=60)
    email: EmailStr
    activo: bool = True


class SocioActualizar(SocioCrear):
    pass


class Socio(SocioCrear):
    id: int
