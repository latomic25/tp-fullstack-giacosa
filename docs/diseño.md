Documento de diseño - Biblioteca de juegos retro

Francesco Giacosa

Políticas de borrado de las claves foráneas

Usé RESTRICT (no deja borrar) cuando lo que se perdería es información importante, y CASCADE (borra junto) cuando las filas no sirven solas.

juego.desarrolladora_id: RESTRICT. No se puede borrar una desarrolladora con juegos.

juego_consola.juego_id: CASCADE. Si se borra el juego, sus filas en la tabla intermedia no tienen sentido.

juego_consola.consola_id: RESTRICT. No se puede borrar una consola con juegos.

juego_genero.juego_id: CASCADE. Igual que con las consolas.

juego_genero.genero_id: RESTRICT. No se puede borrar un género con juegos.

ejemplar (juego_id, consola_id): RESTRICT. No se puede sacar una consola de un juego si hay copias de esa consola. Cuando se borra un juego, el manager borra primero sus ejemplares, después de revisar que no haya préstamos.

prestamo.socio_id: RESTRICT. No se pierde el historial. Si un socio se va, se lo desactiva.

prestamo.ejemplar_id: RESTRICT. Igual, para conservar el historial.

Interfaces y conexión entre capas

InterfaceManager declara crear, obtener, actualizar y eliminar. De ella heredan las siete interfaces (InterfaceJuegos, InterfaceSocios, etc.), y cada una agrega listar con sus filtros y sus consultas propias (ficha, historial, vencidos, etc.).

Cada manager (ManagerJuegos, ManagerSocios, etc.) hereda de su interfaz. Si le faltara un método obligatorio, Python da error al crear el objeto.

El camino de un pedido es este: get_connection abre la conexión, una función de dependencias.py (por ejemplo get_manager_juegos) crea el manager con esa conexión y lo entrega como InterfaceJuegos, y el router lo recibe con Depends y llama al método. Al terminar, get_connection hace commit (o rollback si hubo un error) y cierra. El router no sabe qué clase concreta usa ni cómo se conecta.

Como cada pedido es una sola transacción, los cambios que van juntos (préstamo y disponibilidad del ejemplar, juego con sus consolas y géneros) se guardan todos o ninguno. Para que dos pedidos no presten la misma copia, el ejemplar se marca con un UPDATE que solo cambia si estaba disponible.

Los errores propios son NoEncontrado (404), Conflicto (409) y DatoInvalido (422). Los managers los lanzan y main.py los convierte en respuestas HTTP. También se traducen los errores de psycopg de dato repetido o clave foránea (409) y de base caída (503). Pydantic responde 422 solo cuando los datos no cumplen el modelo.

Endpoints

Los siete recursos (desarrolladoras, consolas, generos, juegos, ejemplares, socios, prestamos) tienen:

- POST /recurso
- GET /recurso
- GET /recurso/{id}
- PUT /recurso/{id}
- DELETE /recurso/{id}

Filtros de los listados:

- desarrolladoras, consolas y generos: nombre
- juegos: titulo, genero_id, consola_id, desarrolladora_id, año_desde, año_hasta, clasificacion
- ejemplares: juego_id, consola_id, estado, disponible
- socios: nombre (busca en nombre y apellido), activo
- prestamos: socio_id, ejemplar_id, estado (vigente, devuelto, vencido)

Consultas relacionadas:

- GET /desarrolladoras/{id}/juegos
- GET /consolas/{id}/juegos
- GET /generos/{id}/juegos
- GET /juegos/{id}/consolas
- GET /juegos/{id}/generos
- GET /juegos/{id}/ejemplares
- GET /juegos/{id}/ficha
- GET /socios/{id}/prestamos
- GET /prestamos/vencidos
- POST /prestamos/{id}/devolucion

Decisiones ante ambigüedades

- La modificación usa PUT: se manda el recurso completo.
- Clasificación por edad: usé E, E10+, T y M.
- Estado de conservación: nuevo, bueno, regular o malo. Un ejemplar en mal estado se puede prestar igual.
- Un préstamo está vencido si no se devolvió y la fecha de vencimiento es anterior a hoy. El mismo día todavía está vigente.
- Para el límite de 3 cuentan todos los préstamos sin devolver.
- El préstamo dura 7 días si no se indica otra cosa, con un máximo de 30.
- La modificación de un préstamo solo cambia la fecha de vencimiento (renovar). No se puede modificar uno devuelto.
- Solo se puede eliminar un préstamo devuelto.
- La disponibilidad de un ejemplar no se edita a mano, la cambian los préstamos. De un ejemplar solo se modifica el estado.
- Un juego con historial de préstamos no se elimina aunque todo esté devuelto, para no perder el historial. Si nunca se prestó, se borra junto con sus ejemplares.
- Lo mismo con un socio o un ejemplar que tengan préstamos registrados.
- Un juego tiene que tener al menos una consola y un género.
- Tampoco se permite cambiar el año de una consola si algún juego queda anterior a su consola más antigua.
- En las consultas relacionadas no devuelvo ids, salvo el del ejemplar (hace falta para prestarlo) y el del préstamo vencido (hace falta para devolverlo).
