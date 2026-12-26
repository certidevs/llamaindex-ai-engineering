import json
import os
import re
import time
from collections import defaultdict, deque
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, Response

from servidor import servidor

load_dotenv()
# clave: (equipo que llama, POST por minuto)
CLAVES = {
    os.environ["CLAVE_ATENCION"]: ("atención", 30),
    os.environ["CLAVE_PRUEBAS"]: ("pruebas", 1),
}
usos = defaultdict(deque)
duenos = {}
RUTA_HANDLER = re.compile(r"/(?:events|results)/([^/]+)|/handlers/([^/]+)(?:/cancel)?")
RUTA_EJECUCION = re.compile(r"/workflows/[^/]+/run-nowait")


@asynccontextmanager
async def ciclo(app):
    async with servidor.contextmanager():  # arranca y para el servidor oficial
        yield


app = FastAPI(lifespan=ciclo)


def rechazo(codigo, motivo):
    return JSONResponse({"detail": motivo}, status_code=codigo)


@app.middleware("http")
async def guardia(request: Request, seguir):
    ruta = request.url.path.rstrip("/") or "/"
    if ruta == "/health":
        return await seguir(request)
    quien = CLAVES.get(request.headers.get("x-api-key"))
    if quien is None:
        return rechazo(401, "falta una clave válida")
    equipo, por_minuto = quien
    if ruta == "/handlers":
        return rechazo(404, "el listado está cerrado")
    ruta_id = RUTA_HANDLER.fullmatch(ruta)
    if ruta_id:
        handler_id = ruta_id.group(1) or ruta_id.group(2)
        if duenos.get(handler_id) != equipo:
            return rechazo(404, "el identificador no existe")
    if request.method == "POST":
        ahora = time.monotonic()
        recientes = usos[equipo]
        while recientes and ahora - recientes[0] > 60:
            recientes.popleft()
        if len(recientes) >= por_minuto:
            return rechazo(429, f"se ha alcanzado el límite de {por_minuto} POST por minuto")
        recientes.append(ahora)

    respuesta = await seguir(request)
    if request.method == "POST" and RUTA_EJECUCION.fullmatch(ruta):
        cuerpo = b"".join([parte async for parte in respuesta.body_iterator])
        try:
            handler_id = json.loads(cuerpo).get("handler_id")
        except (ValueError, AttributeError):
            handler_id = None
        if handler_id:
            duenos[handler_id] = equipo
        return Response(
            content=cuerpo,
            status_code=respuesta.status_code,
            headers=dict(respuesta.headers),
            background=respuesta.background,
        )
    return respuesta


app.mount("/", servidor.app)
