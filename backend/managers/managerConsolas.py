from psycopg import Connection

from errores import Conflicto, NoEncontrado
from interfaces.interfaceConsolas import InterfaceConsolas


class ManagerConsolas(InterfaceConsolas):
    def __init__(self, conexion: Connection):
        self.conexion = conexion

    def listar(self, nombre=None):
        sql = "SELECT * FROM consola"
        valores = []
        if nombre:
            sql += " WHERE nombre ILIKE %s"
            valores.append("%" + nombre + "%")
        return self.conexion.execute(sql + " ORDER BY nombre", valores).fetchall()

    def obtener(self, id: int):
        fila = self.conexion.execute("SELECT * FROM consola WHERE id = %s", (id,)).fetchone()
        if fila is None:
            raise NoEncontrado(f"No existe la consola con id {id}")
        return fila

    def crear(self, datos):
        return self.conexion.execute(
            "INSERT INTO consola (nombre, fabricante, año_lanzamiento) "
            "VALUES (%s, %s, %s) RETURNING *",
            (datos.nombre, datos.fabricante, datos.año_lanzamiento),
        ).fetchone()

    def actualizar(self, id: int, datos):
        self.obtener(id)
        self._revisar_año(id, datos.año_lanzamiento)
        return self.conexion.execute(
            "UPDATE consola SET nombre = %s, fabricante = %s, año_lanzamiento = %s "
            "WHERE id = %s RETURNING *",
            (datos.nombre, datos.fabricante, datos.año_lanzamiento, id),
        ).fetchone()

    def _revisar_año(self, id: int, año: int):
        for juego in self.juegos(id):
            otras = self.conexion.execute(
                "SELECT c.año_lanzamiento FROM consola AS c "
                "JOIN juego_consola AS jc ON jc.consola_id = c.id "
                "WHERE jc.juego_id = %s AND c.id <> %s",
                (juego["id"], id),
            ).fetchall()
            años = [c["año_lanzamiento"] for c in otras] + [año]
            if juego["año_lanzamiento"] < min(años):
                raise Conflicto(f"Con ese año, '{juego['titulo']}' quedaria antes que su consola")

    def eliminar(self, id: int):
        self.obtener(id)
        if self.juegos(id):
            raise Conflicto("No se puede eliminar: la consola tiene juegos")
        self.conexion.execute("DELETE FROM consola WHERE id = %s", (id,))

    def juegos(self, id: int):
        self.obtener(id)
        return self.conexion.execute(
            "SELECT j.* FROM juego AS j "
            "JOIN juego_consola AS jc ON jc.juego_id = j.id "
            "WHERE jc.consola_id = %s ORDER BY j.titulo",
            (id,),
        ).fetchall()
