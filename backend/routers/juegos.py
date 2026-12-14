from typing import List, Optional

from fastapi import APIRouter, Depends, status

from dependencias import get_manager_juegos
from interfaces.interfaceJuegos import InterfaceJuegos
from models.Consola import ConsolaDeJuego
from models.Ejemplar import EjemplarDeJuego
from models.Genero import GeneroDeJuego
from models.Juego import Clasificacion, Juego, JuegoActualizar, JuegoCrear, JuegoFicha

router = APIRouter(prefix="/juegos", tags=["Juegos"])


@router.get("", response_model=List[Juego])
def listar(titulo: Optional[str] = None, genero_id: Optional[int] = None,
           consola_id: Optional[int] = None, desarrolladora_id: Optional[int] = None,
           año_desde: Optional[int] = None, año_hasta: Optional[int] = None,
           clasificacion: Optional[Clasificacion] = None,
           manager: InterfaceJuegos = Depends(get_manager_juegos)):
    return manager.listar(titulo, genero_id, consola_id, desarrolladora_id,
                          año_desde, año_hasta, clasificacion)


@router.post("", response_model=Juego, status_code=status.HTTP_201_CREATED)
def crear(datos: JuegoCrear, manager: InterfaceJuegos = Depends(get_manager_juegos)):
    return manager.crear(datos)


@router.get("/{id}", response_model=Juego)
def obtener(id: int, manager: InterfaceJuegos = Depends(get_manager_juegos)):
    return manager.obtener(id)


@router.put("/{id}", response_model=Juego)
def actualizar(id: int, datos: JuegoActualizar, manager: InterfaceJuegos = Depends(get_manager_juegos)):
    return manager.actualizar(id, datos)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(id: int, manager: InterfaceJuegos = Depends(get_manager_juegos)):
    manager.eliminar(id)


@router.get("/{id}/consolas", response_model=List[ConsolaDeJuego])
def consolas(id: int, manager: InterfaceJuegos = Depends(get_manager_juegos)):
    return manager.consolas(id)


@router.get("/{id}/generos", response_model=List[GeneroDeJuego])
def generos(id: int, manager: InterfaceJuegos = Depends(get_manager_juegos)):
    return manager.generos(id)


@router.get("/{id}/ejemplares", response_model=List[EjemplarDeJuego])
def ejemplares(id: int, manager: InterfaceJuegos = Depends(get_manager_juegos)):
    return manager.ejemplares(id)


@router.get("/{id}/ficha", response_model=JuegoFicha)
def ficha(id: int, manager: InterfaceJuegos = Depends(get_manager_juegos)):
    return manager.ficha(id)
