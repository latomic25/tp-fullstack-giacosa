from datetime import date
from typing import Optional

from pydantic import BaseModel, Field


class PrestamoCrear(BaseModel):
    socio_id: int
    ejemplar_id: int
    dias: int = Field(7, ge=1, le=30)


class PrestamoActualizar(BaseModel):
    fecha_vencimiento: date


class Prestamo(BaseModel):
    id: int
    socio_id: int
    ejemplar_id: int
    socio: str
    titulo: str
    fecha_prestamo: date
    fecha_vencimiento: date
    fecha_devolucion: Optional[date]
    estado: str


class JuegoPrestado(BaseModel):
    titulo: str
    consola: str


class HistorialPrestamo(BaseModel):
    juego: JuegoPrestado
    fecha_prestamo: date
    fecha_vencimiento: date
    fecha_devolucion: Optional[date]
    estado: str


class SocioDelPrestamo(BaseModel):
    nombre: str
    apellido: str
    email: str


class PrestamoVencido(BaseModel):
    prestamo_id: int
    socio: SocioDelPrestamo
    juego: JuegoPrestado
    fecha_vencimiento: date
    dias_atraso: int
