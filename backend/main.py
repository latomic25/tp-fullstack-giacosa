from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from psycopg import errors

from errores import ErrorNegocio
from routers import (consolas, desarrolladoras, ejemplares, generos, juegos,
                     prestamos, socios)

app = FastAPI(title="Biblioteca de juegos retro")

app.include_router(desarrolladoras.router)
app.include_router(consolas.router)
app.include_router(generos.router)
app.include_router(juegos.router)
app.include_router(ejemplares.router)
app.include_router(socios.router)
app.include_router(prestamos.router)


@app.exception_handler(ErrorNegocio)
def error_negocio_handler(request: Request, exc: ErrorNegocio):
    return JSONResponse(status_code=exc.codigo, content={"detail": exc.mensaje})


@app.exception_handler(errors.UniqueViolation)
def repetido_handler(request: Request, exc: errors.UniqueViolation):
    return JSONResponse(status_code=409, content={"detail": "Ya existe (nombre o email repetido)"})


@app.exception_handler(errors.ForeignKeyViolation)
def clave_foranea_handler(request: Request, exc: errors.ForeignKeyViolation):
    return JSONResponse(status_code=409, content={"detail": "Esta relacionado con otros registros"})


@app.exception_handler(errors.OperationalError)
def base_caida_handler(request: Request, exc: errors.OperationalError):
    return JSONResponse(status_code=503, content={"detail": "Base de datos no disponible"})


carpeta_front = Path(__file__).parent.parent / "frontend"
app.mount("/", StaticFiles(directory=carpeta_front, html=True), name="frontend")
