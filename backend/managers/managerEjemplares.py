from psycopg import Connection

from errores import Conflicto, DatoInvalido, NoEncontrado
from interfaces.interfaceEjemplares import InterfaceEjemplares

SELECT_EJEMPLAR = (
    "SELECT e.*, j.titulo, c.nombre AS consola "
    "FROM ejemplar AS e "
    "JOIN juego AS j ON e.juego_id = j.id "
    "JOIN consola AS c ON e.consola_id = c.id"
)


class ManagerEjemplares(InterfaceEjemplares):
    def __init__(self, conexion: Connection):
        self.conexion = conexion

    def listar(self, juego_id=None, consola_id=None, estado=None, disponible=None):
        sql = SELECT_EJEMPLAR + " WHERE TRUE"
        valores = []
        if juego_id is not None:
            sql += " AND e.juego_id = %s"
            valores.append(juego_id)
        if consola_id is not None:
            sql += " AND e.consola_id = %s"
            valores.append(consola_id)
        if estado:
            sql += " AND e.estado = %s"
            valores.append(estado)
        if disponible is not None:
            sql += " AND e.disponible = %s"
            valores.append(disponible)
        return self.conexion.execute(sql + " ORDER BY e.id", valores).fetchall()

    def obtener(self, id: int):
        fila = self.conexion.execute(SELECT_EJEMPLAR + " WHERE e.id = %s", (id,)).fetchone()
        if fila is None:
            raise NoEncontrado(f"No existe el ejemplar con id {id}")
        return fila

    def crear(self, datos):
        if not self.conexion.execute(
            "SELECT * FROM juego_consola WHERE juego_id = %s AND consola_id = %s",
            (datos.juego_id, datos.consola_id),
        ).fetchone():
            raise DatoInvalido("Ese juego no existe o no esta disponible para esa consola")
        nuevo = self.conexion.execute(
            "INSERT INTO ejemplar (juego_id, consola_id, estado) VALUES (%s, %s, %s) RETURNING id",
            (datos.juego_id, datos.consola_id, datos.estado),
        ).fetchone()
        return self.obtener(nuevo["id"])

    def actualizar(self, id: int, datos):
        self.obtener(id)
        self.conexion.execute("UPDATE ejemplar SET estado = %s WHERE id = %s", (datos.estado, id))
        return self.obtener(id)

    def eliminar(self, id: int):
        self.obtener(id)
        if self.conexion.execute(
            "SELECT id FROM prestamo WHERE ejemplar_id = %s", (id,)
        ).fetchone():
            raise Conflicto("No se puede eliminar: el ejemplar tiene prestamos registrados")
        self.conexion.execute("DELETE FROM ejemplar WHERE id = %s", (id,))
