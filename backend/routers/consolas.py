from typing import List, Optional

from fastapi import APIRouter, Depends, status

from dependencias import get_manager_consolas
from interfaces.interfaceConsolas import InterfaceConsolas
from models.Consola import Consola, ConsolaActualizar, ConsolaCrear
from models.Juego import JuegoResumen

router = APIRouter(prefix="/consolas", tags=["Consolas"])


@router.get("", response_model=List[Consola])
def listar(nombre: Optional[str] = None, manager: InterfaceConsolas = Depends(get_manager_consolas)):
    return manager.listar(nombre)


@router.post("", response_model=Consola, status_code=status.HTTP_201_CREATED)
def crear(datos: ConsolaCrear, manager: InterfaceConsolas = Depends(get_manager_consolas)):
    return manager.crear(datos)


@router.get("/{id}", response_model=Consola)
def obtener(id: int, manager: InterfaceConsolas = Depends(get_manager_consolas)):
    return manager.obtener(id)


@router.put("/{id}", response_model=Consola)
def actualizar(id: int, datos: ConsolaActualizar, manager: InterfaceConsolas = Depends(get_manager_consolas)):
    return manager.actualizar(id, datos)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(id: int, manager: InterfaceConsolas = Depends(get_manager_consolas)):
    manager.eliminar(id)


@router.get("/{id}/juegos", response_model=List[JuegoResumen])
def juegos(id: int, manager: InterfaceConsolas = Depends(get_manager_consolas)):
    return manager.juegos(id)
