import asyncio
import json

import httpx

RUTA = "/workflows/atencion"


def cuerpo(mensaje):
    return {"start_event": {"mensaje": mensaje}}


def resultado(datos):
    return datos["result"]["value"]["result"]


async def esperar(cliente):
    print("1. Esperar")
    r = await cliente.post(f"{RUTA}/run", json=cuerpo("¿Hacéis envíos a Canarias?"))
    datos = r.json()
    print(f"  HTTP {r.status_code}  {json.dumps(datos, ensure_ascii=False)}")


async def consultar_despues(cliente):
    print("2. Consultar después, con dos peticiones a la vez")
    ids = []
    for mensaje in ("¿Puedo devolver unos calcetines?", "¿Cuánto tarda a Baleares?"):
        r = await cliente.post(f"{RUTA}/run-nowait", json=cuerpo(mensaje))
        print(f"   encargo {r.json()['handler_id']}: {mensaje}")
        ids.append(r.json()["handler_id"])
    for handler_id in ids:
        r = await cliente.get(f"/handlers/{handler_id}")
        while r.status_code == 202:
            await asyncio.sleep(0.5)
            r = await cliente.get(f"/handlers/{handler_id}")
        datos = resultado(r.json())
        print(f"   {datos['mensaje']} -> {datos['respuesta']}")


async def recibir_avance(cliente):
    print("3. Recibir el avance")
    mensaje = "¿La garantía cubre una suela despegada?"
    r = await cliente.post(f"{RUTA}/run-nowait", json=cuerpo(mensaje))
    ruta = f"/events/{r.json()['handler_id']}"
    parametros = {"sse": "false", "after_sequence": -1}
    async with cliente.stream("GET", ruta, params=parametros) as flujo:
        async for linea in flujo.aiter_lines():
            evento = json.loads(linea)
            valor = evento["value"]
            detalle = valor.get("paso") or valor["result"]["respuesta"]
            print(f"   {evento['type']:9} {detalle}")


async def principal():
    async with httpx.AsyncClient(base_url="http://127.0.0.1:8080", timeout=60) as cliente:
        await esperar(cliente)
        await consultar_despues(cliente)
        await recibir_avance(cliente)


asyncio.run(principal())
