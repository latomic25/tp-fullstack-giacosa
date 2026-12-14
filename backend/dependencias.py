from fastapi import Depends
from psycopg import Connection

from conexion import get_connection
from interfaces.interfaceConsolas import InterfaceConsolas
from interfaces.interfaceDesarrolladoras import InterfaceDesarrolladoras
from interfaces.interfaceEjemplares import InterfaceEjemplares
from interfaces.interfaceGeneros import InterfaceGeneros
from interfaces.interfaceJuegos import InterfaceJuegos
from interfaces.interfacePrestamos import InterfacePrestamos
from interfaces.interfaceSocios import InterfaceSocios
from managers.managerConsolas import ManagerConsolas
from managers.managerDesarrolladoras import ManagerDesarrolladoras
from managers.managerEjemplares import ManagerEjemplares
from managers.managerGeneros import ManagerGeneros
from managers.managerJuegos import ManagerJuegos
from managers.managerPrestamos import ManagerPrestamos
from managers.managerSocios import ManagerSocios


def get_manager_desarrolladoras(conexion: Connection = Depends(get_connection)) -> InterfaceDesarrolladoras:
    return ManagerDesarrolladoras(conexion)


def get_manager_consolas(conexion: Connection = Depends(get_connection)) -> InterfaceConsolas:
    return ManagerConsolas(conexion)


def get_manager_generos(conexion: Connection = Depends(get_connection)) -> InterfaceGeneros:
    return ManagerGeneros(conexion)


def get_manager_juegos(conexion: Connection = Depends(get_connection)) -> InterfaceJuegos:
    return ManagerJuegos(conexion)


def get_manager_ejemplares(conexion: Connection = Depends(get_connection)) -> InterfaceEjemplares:
    return ManagerEjemplares(conexion)


def get_manager_socios(conexion: Connection = Depends(get_connection)) -> InterfaceSocios:
    return ManagerSocios(conexion)


def get_manager_prestamos(conexion: Connection = Depends(get_connection)) -> InterfacePrestamos:
    return ManagerPrestamos(conexion)
