from datetime import date, timedelta

from psycopg import Connection

from errores import Conflicto, DatoInvalido, NoEncontrado
from interfaces.interfacePrestamos import InterfacePrestamos

MAXIMO_VIGENTES = 3

SELECT_PRESTAMO = (
    "SELECT p.*, s.nombre || ' ' || s.apellido AS socio, j.titulo "
    "FROM prestamo AS p "
    "JOIN socio AS s ON p.socio_id = s.id "
    "JOIN ejemplar AS e ON p.ejemplar_id = e.id "
    "JOIN juego AS j ON e.juego_id = j.id"
)


def calcular_estado(prestamo: dict, hoy: date) -> str:
    if prestamo["fecha_devolucion"]:
        return "devuelto"
    if prestamo["fecha_vencimiento"] < hoy:
        return "vencido"
    return "vigente"


class ManagerPrestamos(InterfacePrestamos):
    def __init__(self, conexion: Connection):
        self.conexion = conexion

    def listar(self, socio_id=None, ejemplar_id=None, estado=None):
        sql = SELECT_PRESTAMO + " WHERE TRUE"
        valores = []
        if socio_id is not None:
            sql += " AND p.socio_id = %s"
            valores.append(socio_id)
        if ejemplar_id is not None:
            sql += " AND p.ejemplar_id = %s"
            valores.append(ejemplar_id)
        if estado == "devuelto":
            sql += " AND p.fecha_devolucion IS NOT NULL"
        if estado == "vigente":
            sql += " AND p.fecha_devolucion IS NULL AND p.fecha_vencimiento >= %s"
            valores.append(date.today())
        if estado == "vencido":
            sql += " AND p.fecha_devolucion IS NULL AND p.fecha_vencimiento < %s"
            valores.append(date.today())

        prestamos = self.conexion.execute(sql + " ORDER BY p.id DESC", valores).fetchall()
        for p in prestamos:
            p["estado"] = calcular_estado(p, date.today())
        return prestamos

    def obtener(self, id: int):
        prestamo = self.conexion.execute(SELECT_PRESTAMO + " WHERE p.id = %s", (id,)).fetchone()
        if prestamo is None:
            raise NoEncontrado(f"No existe el prestamo con id {id}")
        prestamo["estado"] = calcular_estado(prestamo, date.today())
        return prestamo

    def crear(self, datos):
        hoy = date.today()

        socio = self.conexion.execute(
            "SELECT * FROM socio WHERE id = %s", (datos.socio_id,)
        ).fetchone()
        if socio is None:
            raise NoEncontrado("El socio no existe")
        if not socio["activo"]:
            raise Conflicto("El socio no esta activo")

        sin_devolver = self.conexion.execute(
            "SELECT * FROM prestamo WHERE socio_id = %s AND fecha_devolucion IS NULL",
            (datos.socio_id,),
        ).fetchall()
        for p in sin_devolver:
            if calcular_estado(p, hoy) == "vencido":
                raise Conflicto("El socio tiene prestamos vencidos")
        if len(sin_devolver) >= MAXIMO_VIGENTES:
            raise Conflicto(f"El socio ya tiene {MAXIMO_VIGENTES} prestamos vigentes")

        if not self.conexion.execute(
            "SELECT id FROM ejemplar WHERE id = %s", (datos.ejemplar_id,)
        ).fetchone():
            raise NoEncontrado("El ejemplar no existe")

        cambiados = self.conexion.execute(
            "UPDATE ejemplar SET disponible = FALSE WHERE id = %s AND disponible = TRUE",
            (datos.ejemplar_id,),
        ).rowcount
        if cambiados == 0:
            raise Conflicto("El ejemplar no esta disponible")

        nuevo = self.conexion.execute(
            "INSERT INTO prestamo (socio_id, ejemplar_id, fecha_prestamo, fecha_vencimiento) "
            "VALUES (%s, %s, %s, %s) RETURNING id",
            (datos.socio_id, datos.ejemplar_id, hoy, hoy + timedelta(days=datos.dias)),
        ).fetchone()
        return self.obtener(nuevo["id"])

    def actualizar(self, id: int, datos):
        prestamo = self.obtener(id)
        if prestamo["fecha_devolucion"]:
            raise Conflicto("No se puede modificar un prestamo devuelto")
        if datos.fecha_vencimiento < prestamo["fecha_prestamo"]:
            raise DatoInvalido("El vencimiento no puede ser anterior al prestamo")
        self.conexion.execute(
            "UPDATE prestamo SET fecha_vencimiento = %s WHERE id = %s",
            (datos.fecha_vencimiento, id),
        )
        return self.obtener(id)

    def devolver(self, id: int):
        prestamo = self.obtener(id)
        if prestamo["fecha_devolucion"]:
            raise Conflicto("Ese prestamo ya fue devuelto")
        self.conexion.execute(
            "UPDATE prestamo SET fecha_devolucion = %s WHERE id = %s", (date.today(), id)
        )
        self.conexion.execute(
            "UPDATE ejemplar SET disponible = TRUE WHERE id = %s", (prestamo["ejemplar_id"],)
        )
        return self.obtener(id)

    def eliminar(self, id: int):
        if not self.obtener(id)["fecha_devolucion"]:
            raise Conflicto("Primero hay que registrar la devolucion")
        self.conexion.execute("DELETE FROM prestamo WHERE id = %s", (id,))

    def vencidos(self):
        hoy = date.today()
        filas = self.conexion.execute(
            "SELECT p.id, p.fecha_vencimiento, s.nombre, s.apellido, s.email, "
            "j.titulo, c.nombre AS consola "
            "FROM prestamo AS p "
            "JOIN socio AS s ON p.socio_id = s.id "
            "JOIN ejemplar AS e ON p.ejemplar_id = e.id "
            "JOIN juego AS j ON e.juego_id = j.id "
            "JOIN consola AS c ON e.consola_id = c.id "
            "WHERE p.fecha_devolucion IS NULL AND p.fecha_vencimiento < %s "
            "ORDER BY p.fecha_vencimiento",
            (hoy,),
        ).fetchall()

        vencidos = []
        for p in filas:
            vencidos.append({
                "prestamo_id": p["id"],
                "socio": {"nombre": p["nombre"], "apellido": p["apellido"], "email": p["email"]},
                "juego": {"titulo": p["titulo"], "consola": p["consola"]},
                "fecha_vencimiento": p["fecha_vencimiento"],
                "dias_atraso": (hoy - p["fecha_vencimiento"]).days,
            })
        return vencidos
