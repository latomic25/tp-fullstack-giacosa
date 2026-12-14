from psycopg import Connection

from errores import Conflicto, NoEncontrado
from interfaces.interfaceDesarrolladoras import InterfaceDesarrolladoras


class ManagerDesarrolladoras(InterfaceDesarrolladoras):
    def __init__(self, conexion: Connection):
        self.conexion = conexion

    def listar(self, nombre=None):
        sql = "SELECT * FROM desarrolladora"
        valores = []
        if nombre:
            sql += " WHERE nombre ILIKE %s"
            valores.append("%" + nombre + "%")
        return self.conexion.execute(sql + " ORDER BY nombre", valores).fetchall()

    def obtener(self, id: int):
        fila = self.conexion.execute(
            "SELECT * FROM desarrolladora WHERE id = %s", (id,)
        ).fetchone()
        if fila is None:
            raise NoEncontrado(f"No existe la desarrolladora con id {id}")
        return fila

    def crear(self, datos):
        return self.conexion.execute(
            "INSERT INTO desarrolladora (nombre, pais) VALUES (%s, %s) RETURNING *",
            (datos.nombre, datos.pais),
        ).fetchone()

    def actualizar(self, id: int, datos):
        self.obtener(id)
        return self.conexion.execute(
            "UPDATE desarrolladora SET nombre = %s, pais = %s WHERE id = %s RETURNING *",
            (datos.nombre, datos.pais, id),
        ).fetchone()

    def eliminar(self, id: int):
        self.obtener(id)
        if self.conexion.execute(
            "SELECT id FROM juego WHERE desarrolladora_id = %s", (id,)
        ).fetchone():
            raise Conflicto("No se puede eliminar: la desarrolladora tiene juegos")
        self.conexion.execute("DELETE FROM desarrolladora WHERE id = %s", (id,))

    def juegos(self, id: int):
        self.obtener(id)
        return self.conexion.execute(
            "SELECT * FROM juego WHERE desarrolladora_id = %s ORDER BY titulo", (id,)
        ).fetchall()
