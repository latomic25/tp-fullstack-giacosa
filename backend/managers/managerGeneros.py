from psycopg import Connection

from errores import Conflicto, NoEncontrado
from interfaces.interfaceGeneros import InterfaceGeneros


class ManagerGeneros(InterfaceGeneros):
    def __init__(self, conexion: Connection):
        self.conexion = conexion

    def listar(self, nombre=None):
        sql = "SELECT * FROM genero"
        valores = []
        if nombre:
            sql += " WHERE nombre ILIKE %s"
            valores.append("%" + nombre + "%")
        return self.conexion.execute(sql + " ORDER BY nombre", valores).fetchall()

    def obtener(self, id: int):
        fila = self.conexion.execute("SELECT * FROM genero WHERE id = %s", (id,)).fetchone()
        if fila is None:
            raise NoEncontrado(f"No existe el genero con id {id}")
        return fila

    def crear(self, datos):
        return self.conexion.execute(
            "INSERT INTO genero (nombre) VALUES (%s) RETURNING *", (datos.nombre,)
        ).fetchone()

    def actualizar(self, id: int, datos):
        self.obtener(id)
        return self.conexion.execute(
            "UPDATE genero SET nombre = %s WHERE id = %s RETURNING *", (datos.nombre, id)
        ).fetchone()

    def eliminar(self, id: int):
        self.obtener(id)
        if self.juegos(id):
            raise Conflicto("No se puede eliminar: el genero tiene juegos")
        self.conexion.execute("DELETE FROM genero WHERE id = %s", (id,))

    def juegos(self, id: int):
        self.obtener(id)
        return self.conexion.execute(
            "SELECT j.* FROM juego AS j "
            "JOIN juego_genero AS jg ON jg.juego_id = j.id "
            "WHERE jg.genero_id = %s ORDER BY j.titulo",
            (id,),
        ).fetchall()
