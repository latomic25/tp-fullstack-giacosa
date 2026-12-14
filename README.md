Trabajo práctico LPR3 - Biblioteca de juegos retro

Francesco Giacosa

Es una API hecha con FastAPI y una base PostgreSQL en Supabase para manejar una biblioteca de juegos retro: se cargan juegos, consolas, géneros, desarrolladoras, ejemplares y socios, y se registran préstamos y devoluciones. También le hice una página simple en HTML, CSS y JavaScript para usarla sin Postman.

![Pantalla de juegos](docs/imagenes/juegos.png)

![Pantalla de préstamos](docs/imagenes/prestamos.png)

Cómo instalarlo y ejecutarlo

La base está en Supabase. Creé las 9 tablas desde el SQL Editor, con las columnas y relaciones que se ven en el diagrama de más abajo. Los id son enteros autonuméricos.

Después copio el archivo .env.example con el nombre .env y pego la cadena de conexión de mi proyecto (botón Connect, opción Session pooler), cambiando la contraseña. Si la contraseña tiene @ se escribe %40 y si tiene # se escribe %23.

En la carpeta del proyecto instalo las dependencias:

pip install -r requirements.txt

Entro a la carpeta del backend:

cd backend

Y levanto el servidor:

fastapi dev main.py

La página queda en http://localhost:8000 y la documentación para probar los endpoints en http://localhost:8000/docs

Cómo está organizado

En backend/routers están las rutas, un archivo por recurso. Solo reciben el pedido, llaman al manager y devuelven la respuesta.

En backend/interfaces están las clases abstractas que dicen qué métodos tiene que tener cada manager.

En backend/managers está la lógica: las reglas de negocio y las consultas SQL.

En backend/models están los modelos de Pydantic para crear, actualizar y leer.

El archivo conexion.py abre la conexión, dependencias.py arma cada manager con su conexión, errores.py tiene los errores propios y main.py une todo.

En frontend está la página, con un módulo de JavaScript por sección, y en docs está el documento de diseño.

El orden siempre es router, manager, base de datos. Lo hice así para que si cambia algo de la base solo tenga que tocar los managers.

Diagrama entidad relación

![Diagrama entidad relación](docs/imagenes/der.png)

Por qué armé así las tablas

Desarrolladora, consola y género tienen su propia tabla para no repetir el mismo texto en cada juego. Si hay que corregir un nombre se corrige en un solo lugar.

Un juego tiene una sola desarrolladora, por eso juego guarda desarrolladora_id.

Un juego puede estar en varias consolas y tener varios géneros, y a la vez cada consola y género tiene muchos juegos. Como son relaciones muchos a muchos usé las tablas intermedias juego_consola y juego_genero.

El ejemplar es la copia física. Lo separé del juego porque puede haber varias copias del mismo juego, cada una con su estado. Su clave foránea apunta a juego_consola (las dos columnas juntas), así no se puede cargar una copia en una consola donde ese juego no salió.

El préstamo une un socio con un ejemplar. No guardo si está vigente, vencido o devuelto, se calcula con las fechas, porque si lo guardara habría que actualizarlo todos los días. Si fecha_devolucion está vacía todavía no se devolvió.

Decisiones que tomé

Me conecto a Supabase con psycopg 3, usando el Session pooler, y escribo las consultas en SQL. Los valores siempre van con %s para evitar inyección SQL.

La conexión se entrega con yield: si todo sale bien hace commit y si algo falla hace rollback. Gracias a eso, al prestar un juego el préstamo y el cambio del ejemplar se guardan juntos o no se guarda ninguno.

Las reglas de negocio están en los managers. La base también tiene claves foráneas y restricciones, pero quedan como respaldo.

El frontend lo sirve el mismo FastAPI, así se ejecuta todo con un solo comando y no hay problemas de CORS.
