from typing import List, Optional

from fastapi import APIRouter, Depends, status

from dependencias import get_manager_generos
from interfaces.interfaceGeneros import InterfaceGeneros
from models.Genero import Genero, GeneroActualizar, GeneroCrear
from models.Juego import JuegoResumen

router = APIRouter(prefix="/generos", tags=["Generos"])


@router.get("", response_model=List[Genero])
def listar(nombre: Optional[str] = None, manager: InterfaceGeneros = Depends(get_manager_generos)):
    return manager.listar(nombre)


@router.post("", response_model=Genero, status_code=status.HTTP_201_CREATED)
def crear(datos: GeneroCrear, manager: InterfaceGeneros = Depends(get_manager_generos)):
    return manager.crear(datos)


@router.get("/{id}", response_model=Genero)
def obtener(id: int, manager: InterfaceGeneros = Depends(get_manager_generos)):
    return manager.obtener(id)


@router.put("/{id}", response_model=Genero)
def actualizar(id: int, datos: GeneroActualizar, manager: InterfaceGeneros = Depends(get_manager_generos)):
    return manager.actualizar(id, datos)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(id: int, manager: InterfaceGeneros = Depends(get_manager_generos)):
    manager.eliminar(id)


@router.get("/{id}/juegos", response_model=List[JuegoResumen])
def juegos(id: int, manager: InterfaceGeneros = Depends(get_manager_generos)):
    return manager.juegos(id)
