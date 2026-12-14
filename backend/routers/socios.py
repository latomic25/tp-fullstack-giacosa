from typing import List, Optional

from fastapi import APIRouter, Depends, status

from dependencias import get_manager_socios
from interfaces.interfaceSocios import InterfaceSocios
from models.Prestamo import HistorialPrestamo
from models.Socio import Socio, SocioActualizar, SocioCrear

router = APIRouter(prefix="/socios", tags=["Socios"])


@router.get("", response_model=List[Socio])
def listar(nombre: Optional[str] = None, activo: Optional[bool] = None,
           manager: InterfaceSocios = Depends(get_manager_socios)):
    return manager.listar(nombre, activo)


@router.post("", response_model=Socio, status_code=status.HTTP_201_CREATED)
def crear(datos: SocioCrear, manager: InterfaceSocios = Depends(get_manager_socios)):
    return manager.crear(datos)


@router.get("/{id}", response_model=Socio)
def obtener(id: int, manager: InterfaceSocios = Depends(get_manager_socios)):
    return manager.obtener(id)


@router.put("/{id}", response_model=Socio)
def actualizar(id: int, datos: SocioActualizar, manager: InterfaceSocios = Depends(get_manager_socios)):
    return manager.actualizar(id, datos)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(id: int, manager: InterfaceSocios = Depends(get_manager_socios)):
    manager.eliminar(id)


@router.get("/{id}/prestamos", response_model=List[HistorialPrestamo])
def historial(id: int, manager: InterfaceSocios = Depends(get_manager_socios)):
    return manager.historial(id)
