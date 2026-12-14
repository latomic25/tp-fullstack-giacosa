from typing import List, Optional

from fastapi import APIRouter, Depends, status

from dependencias import get_manager_ejemplares
from interfaces.interfaceEjemplares import InterfaceEjemplares
from models.Ejemplar import Ejemplar, EjemplarActualizar, EjemplarCrear, Estado

router = APIRouter(prefix="/ejemplares", tags=["Ejemplares"])


@router.get("", response_model=List[Ejemplar])
def listar(juego_id: Optional[int] = None, consola_id: Optional[int] = None,
           estado: Optional[Estado] = None, disponible: Optional[bool] = None,
           manager: InterfaceEjemplares = Depends(get_manager_ejemplares)):
    return manager.listar(juego_id, consola_id, estado, disponible)


@router.post("", response_model=Ejemplar, status_code=status.HTTP_201_CREATED)
def crear(datos: EjemplarCrear, manager: InterfaceEjemplares = Depends(get_manager_ejemplares)):
    return manager.crear(datos)


@router.get("/{id}", response_model=Ejemplar)
def obtener(id: int, manager: InterfaceEjemplares = Depends(get_manager_ejemplares)):
    return manager.obtener(id)


@router.put("/{id}", response_model=Ejemplar)
def actualizar(id: int, datos: EjemplarActualizar, manager: InterfaceEjemplares = Depends(get_manager_ejemplares)):
    return manager.actualizar(id, datos)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(id: int, manager: InterfaceEjemplares = Depends(get_manager_ejemplares)):
    manager.eliminar(id)
