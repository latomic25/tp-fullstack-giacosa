from typing import List, Literal, Optional

from fastapi import APIRouter, Depends, status

from dependencias import get_manager_prestamos
from interfaces.interfacePrestamos import InterfacePrestamos
from models.Prestamo import Prestamo, PrestamoActualizar, PrestamoCrear, PrestamoVencido

router = APIRouter(prefix="/prestamos", tags=["Prestamos"])


@router.get("", response_model=List[Prestamo])
def listar(socio_id: Optional[int] = None, ejemplar_id: Optional[int] = None,
           estado: Optional[Literal["vigente", "devuelto", "vencido"]] = None,
           manager: InterfacePrestamos = Depends(get_manager_prestamos)):
    return manager.listar(socio_id, ejemplar_id, estado)

@router.get("/vencidos", response_model=List[PrestamoVencido])
def vencidos(manager: InterfacePrestamos = Depends(get_manager_prestamos)):
    return manager.vencidos()


@router.post("/{id}/devolucion", response_model=Prestamo)
def devolver(id: int, manager: InterfacePrestamos = Depends(get_manager_prestamos)):
    return manager.devolver(id)


@router.post("", response_model=Prestamo, status_code=status.HTTP_201_CREATED)
def crear(datos: PrestamoCrear, manager: InterfacePrestamos = Depends(get_manager_prestamos)):
    return manager.crear(datos)


@router.get("/{id}", response_model=Prestamo)
def obtener(id: int, manager: InterfacePrestamos = Depends(get_manager_prestamos)):
    return manager.obtener(id)


@router.put("/{id}", response_model=Prestamo)
def actualizar(id: int, datos: PrestamoActualizar, manager: InterfacePrestamos = Depends(get_manager_prestamos)):
    return manager.actualizar(id, datos)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(id: int, manager: InterfacePrestamos = Depends(get_manager_prestamos)):
    manager.eliminar(id)
