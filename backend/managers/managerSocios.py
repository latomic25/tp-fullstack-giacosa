from datetime import date

from psycopg import Connection

from errores import Conflicto, NoEncontrado
from interfaces.interfaceSocios import InterfaceSocios
from managers.managerPrestamos import calcular_estado


class ManagerSocios(InterfaceSocios):
    def __init__(self, conexion: Connection):
        self.conexion = conexion

    def listar(self, nombre=None, activo=None):
        sql = "SELECT * FROM socio WHERE TRUE"
        valores = []
        if nombre:
            sql += " AND (nombre ILIKE %s OR apellido ILIKE %s)"
            valores.append("%" + nombre + "%")
            valores.append("%" + nombre + "%")
        if activo is not None:
            sql += " AND activo = %s"
            valores.append(activo)
        return self.conexion.execute(sql + " ORDER BY apellido, nombre", valores).fetchall()

    def obtener(self, id: int):
        fila = self.conexion.execute("SELECT * FROM socio WHERE id = %s", (id,)).fetchone()
        if fila is None:
            raise NoEncontrado(f"No existe el socio con id {id}")
        return fila

    def crear(self, datos):
        return self.conexion.execute(
            "INSERT INTO socio (nombre, apellido, email, activo) "
            "VALUES (%s, %s, %s, %s) RETURNING *",
            (datos.nombre, datos.apellido, datos.email, datos.activo),
        ).fetchone()

    def actualizar(self, id: int, datos):
        self.obtener(id)
        return self.conexion.execute(
            "UPDATE socio SET nombre = %s, apellido = %s, email = %s, activo = %s "
            "WHERE id = %s RETURNING *",
            (datos.nombre, datos.apellido, datos.email, datos.activo, id),
        ).fetchone()

    def eliminar(self, id: int):
        self.obtener(id)
        if self.conexion.execute("SELECT id FROM prestamo WHERE socio_id = %s", (id,)).fetchone():
            raise Conflicto("El socio tiene prestamos registrados. Se puede desactivar")
        self.conexion.execute("DELETE FROM socio WHERE id = %s", (id,))

    def historial(self, id: int):
        self.obtener(id)
        prestamos = self.conexion.execute(
            "SELECT p.*, j.titulo, c.nombre AS consola "
            "FROM prestamo AS p "
            "JOIN ejemplar AS e ON p.ejemplar_id = e.id "
            "JOIN juego AS j ON e.juego_id = j.id "
            "JOIN consola AS c ON e.consola_id = c.id "
            "WHERE p.socio_id = %s ORDER BY p.fecha_prestamo DESC",
            (id,),
        ).fetchall()
        for p in prestamos:
            p["juego"] = {"titulo": p["titulo"], "consola": p["consola"]}
            p["estado"] = calcular_estado(p, date.today())
        return prestamos
