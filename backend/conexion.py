import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    conexion = psycopg.connect(DATABASE_URL, row_factory=dict_row)
    try:
        yield conexion
    except Exception:
        conexion.rollback()
        raise
    else:
        conexion.commit()
    finally:
        conexion.close()
