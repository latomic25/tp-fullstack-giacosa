from typing import List, Optional

from fastapi import APIRouter, Depends, status

from dependencias import get_manager_desarrolladoras
from interfaces.interfaceDesarrolladoras import InterfaceDesarrolladoras
from models.Desarrolladora import Desarrolladora, DesarrolladoraActualizar, DesarrolladoraCrear
from models.Juego import JuegoResumen

router = APIRouter(prefix="/desarrolladoras", tags=["Desarrolladoras"])


@router.get("", response_model=List[Desarrolladora])
def listar(nombre: Optional[str] = None, manager: InterfaceDesarrolladoras = Depends(get_manager_desarrolladoras)):
    return manager.listar(nombre)


@router.post("", response_model=Desarrolladora, status_code=status.HTTP_201_CREATED)
def crear(datos: DesarrolladoraCrear, manager: InterfaceDesarrolladoras = Depends(get_manager_desarrolladoras)):
    return manager.crear(datos)


@router.get("/{id}", response_model=Desarrolladora)
def obtener(id: int, manager: InterfaceDesarrolladoras = Depends(get_manager_desarrolladoras)):
    return manager.obtener(id)


@router.put("/{id}", response_model=Desarrolladora)
def actualizar(id: int, datos: DesarrolladoraActualizar, manager: InterfaceDesarrolladoras = Depends(get_manager_desarrolladoras)):
    return manager.actualizar(id, datos)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(id: int, manager: InterfaceDesarrolladoras = Depends(get_manager_desarrolladoras)):
    manager.eliminar(id)


@router.get("/{id}/juegos", response_model=List[JuegoResumen])
def juegos(id: int, manager: InterfaceDesarrolladoras = Depends(get_manager_desarrolladoras)):
    return manager.juegos(id)
