from psycopg import Connection

from errores import Conflicto, DatoInvalido, NoEncontrado
from interfaces.interfaceJuegos import InterfaceJuegos


class ManagerJuegos(InterfaceJuegos):
    def __init__(self, conexion: Connection):
        self.conexion = conexion

    def listar(self, titulo=None, genero_id=None, consola_id=None, desarrolladora_id=None,
               año_desde=None, año_hasta=None, clasificacion=None):
        if año_desde and año_hasta and año_desde > año_hasta:
            raise DatoInvalido("año_desde no puede ser mayor que año_hasta")

        sql = "SELECT * FROM juego WHERE TRUE"
        valores = []
        if titulo:
            sql += " AND titulo ILIKE %s"
            valores.append("%" + titulo + "%")
        if genero_id is not None:
            sql += " AND id IN (SELECT juego_id FROM juego_genero WHERE genero_id = %s)"
            valores.append(genero_id)
        if consola_id is not None:
            sql += " AND id IN (SELECT juego_id FROM juego_consola WHERE consola_id = %s)"
            valores.append(consola_id)
        if desarrolladora_id is not None:
            sql += " AND desarrolladora_id = %s"
            valores.append(desarrolladora_id)
        if año_desde is not None:
            sql += " AND año_lanzamiento >= %s"
            valores.append(año_desde)
        if año_hasta is not None:
            sql += " AND año_lanzamiento <= %s"
            valores.append(año_hasta)
        if clasificacion:
            sql += " AND clasificacion = %s"
            valores.append(clasificacion)

        juegos = self.conexion.execute(sql + " ORDER BY titulo", valores).fetchall()
        return self._agregar_ids(juegos)

    def _agregar_ids(self, juegos):
        consolas = self.conexion.execute("SELECT * FROM juego_consola").fetchall()
        generos = self.conexion.execute("SELECT * FROM juego_genero").fetchall()
        for juego in juegos:
            juego["consolas_ids"] = [f["consola_id"] for f in consolas if f["juego_id"] == juego["id"]]
            juego["generos_ids"] = [f["genero_id"] for f in generos if f["juego_id"] == juego["id"]]
        return juegos

    def obtener(self, id: int):
        juego = self.conexion.execute("SELECT * FROM juego WHERE id = %s", (id,)).fetchone()
        if juego is None:
            raise NoEncontrado(f"No existe el juego con id {id}")
        return self._agregar_ids([juego])[0]

    def _validar(self, datos, consolas_ids, generos_ids):
        if not self.conexion.execute(
            "SELECT id FROM desarrolladora WHERE id = %s", (datos.desarrolladora_id,)
        ).fetchone():
            raise DatoInvalido("La desarrolladora no existe")

        años = []
        for consola_id in consolas_ids:
            consola = self.conexion.execute(
                "SELECT año_lanzamiento FROM consola WHERE id = %s", (consola_id,)
            ).fetchone()
            if consola is None:
                raise DatoInvalido(f"La consola {consola_id} no existe")
            años.append(consola["año_lanzamiento"])

        for genero_id in generos_ids:
            if not self.conexion.execute(
                "SELECT id FROM genero WHERE id = %s", (genero_id,)
            ).fetchone():
                raise DatoInvalido(f"El genero {genero_id} no existe")

        if datos.año_lanzamiento < min(años):
            raise DatoInvalido(
                f"El juego no puede ser anterior a {min(años)}, el año de su consola mas antigua"
            )

    def _agregar_consola(self, juego_id: int, consola_id: int):
        self.conexion.execute(
            "INSERT INTO juego_consola (juego_id, consola_id) VALUES (%s, %s)",
            (juego_id, consola_id),
        )

    def _agregar_genero(self, juego_id: int, genero_id: int):
        self.conexion.execute(
            "INSERT INTO juego_genero (juego_id, genero_id) VALUES (%s, %s)",
            (juego_id, genero_id),
        )

    def crear(self, datos):
        consolas_ids = set(datos.consolas_ids)
        generos_ids = set(datos.generos_ids)
        self._validar(datos, consolas_ids, generos_ids)

        juego = self.conexion.execute(
            "INSERT INTO juego (titulo, año_lanzamiento, clasificacion, desarrolladora_id) "
            "VALUES (%s, %s, %s, %s) RETURNING id",
            (datos.titulo, datos.año_lanzamiento, datos.clasificacion, datos.desarrolladora_id),
        ).fetchone()
        for consola_id in consolas_ids:
            self._agregar_consola(juego["id"], consola_id)
        for genero_id in generos_ids:
            self._agregar_genero(juego["id"], genero_id)
        return self.obtener(juego["id"])

    def actualizar(self, id: int, datos):
        actual = self.obtener(id)
        consolas_ids = set(datos.consolas_ids)
        generos_ids = set(datos.generos_ids)
        self._validar(datos, consolas_ids, generos_ids)

        self.conexion.execute(
            "UPDATE juego SET titulo = %s, año_lanzamiento = %s, clasificacion = %s, "
            "desarrolladora_id = %s WHERE id = %s",
            (datos.titulo, datos.año_lanzamiento, datos.clasificacion,
             datos.desarrolladora_id, id),
        )

        for consola_id in actual["consolas_ids"]:
            if consola_id not in consolas_ids:
                if self.conexion.execute(
                    "SELECT id FROM ejemplar WHERE juego_id = %s AND consola_id = %s",
                    (id, consola_id),
                ).fetchone():
                    raise Conflicto("No se puede quitar una consola que tiene ejemplares")
                self.conexion.execute(
                    "DELETE FROM juego_consola WHERE juego_id = %s AND consola_id = %s",
                    (id, consola_id),
                )
        for consola_id in consolas_ids:
            if consola_id not in actual["consolas_ids"]:
                self._agregar_consola(id, consola_id)

        self.conexion.execute("DELETE FROM juego_genero WHERE juego_id = %s", (id,))
        for genero_id in generos_ids:
            self._agregar_genero(id, genero_id)
        return self.obtener(id)

    def eliminar(self, id: int):
        self.obtener(id)
        if self.conexion.execute(
            "SELECT id FROM ejemplar WHERE juego_id = %s AND disponible = FALSE", (id,)
        ).fetchone():
            raise Conflicto("No se puede eliminar: el juego tiene ejemplares prestados")
        if self.conexion.execute(
            "SELECT p.id FROM prestamo AS p JOIN ejemplar AS e ON p.ejemplar_id = e.id "
            "WHERE e.juego_id = %s",
            (id,),
        ).fetchone():
            raise Conflicto("No se puede eliminar: se perderia el historial de prestamos")
        self.conexion.execute("DELETE FROM ejemplar WHERE juego_id = %s", (id,))
        self.conexion.execute("DELETE FROM juego WHERE id = %s", (id,))

    def consolas(self, id: int):
        self.obtener(id)
        return self.conexion.execute(
            "SELECT c.* FROM consola AS c "
            "JOIN juego_consola AS jc ON jc.consola_id = c.id "
            "WHERE jc.juego_id = %s ORDER BY c.nombre",
            (id,),
        ).fetchall()

    def generos(self, id: int):
        self.obtener(id)
        return self.conexion.execute(
            "SELECT g.* FROM genero AS g "
            "JOIN juego_genero AS jg ON jg.genero_id = g.id "
            "WHERE jg.juego_id = %s ORDER BY g.nombre",
            (id,),
        ).fetchall()

    def ejemplares(self, id: int):
        self.obtener(id)
        return self.conexion.execute(
            "SELECT e.id, c.nombre AS consola, e.estado, e.disponible "
            "FROM ejemplar AS e JOIN consola AS c ON e.consola_id = c.id "
            "WHERE e.juego_id = %s ORDER BY e.id",
            (id,),
        ).fetchall()

    def ficha(self, id: int):
        juego = self.obtener(id)
        juego["desarrolladora"] = self.conexion.execute(
            "SELECT nombre, pais FROM desarrolladora WHERE id = %s",
            (juego["desarrolladora_id"],),
        ).fetchone()
        juego["consolas"] = self.consolas(id)
        juego["generos"] = self.generos(id)
        juego["ejemplares_disponibles"] = self.conexion.execute(
            "SELECT COUNT(*) AS total FROM ejemplar WHERE juego_id = %s AND disponible = TRUE",
            (id,),
        ).fetchone()["total"]
        return juego
