import asyncio
import os

import httpx
from dotenv import load_dotenv

load_dotenv()
URL = "http://127.0.0.1:8090/workflows/atencion/run"
CUERPO = {"start_event": {"mensaje": "¿Cuánto cuesta el envío urgente?"}}


async def principal():
    async with httpx.AsyncClient(timeout=60) as cliente:
        pruebas = {"x-api-key": os.environ["CLAVE_PRUEBAS"]}
        r = await cliente.post(URL + "-nowait", json=CUERPO)
        print(f"{'Sin clave':12} {r.status_code}  {r.json()['detail']}")
        r = await cliente.post(URL + "-nowait", json=CUERPO, headers=pruebas)
        handler_id = r.json()["handler_id"]
        print(f"{'Con clave':12} {r.status_code}  ejecución admitida")
        r = await cliente.get(
            f"http://127.0.0.1:8090/handlers/{handler_id}", headers=pruebas
        )
        while r.status_code == 202:
            await asyncio.sleep(0.5)
            r = await cliente.get(
                f"http://127.0.0.1:8090/handlers/{handler_id}", headers=pruebas
            )
        print(f"{'Mismo equipo':12} {r.status_code}  puede consultar su trabajo")
        atencion = {"x-api-key": os.environ["CLAVE_ATENCION"]}
        r = await cliente.get(
            f"http://127.0.0.1:8090/handlers/{handler_id}", headers=atencion
        )
        print(f"{'Otro equipo':12} {r.status_code}  {r.json()['detail']}")
        r = await cliente.post(URL + "-nowait", json=CUERPO, headers=pruebas)
        motivo = r.json().get("detail", "ejecución admitida")
        print(f"{'Otra vez':12} {r.status_code}  {motivo}")
        r = await cliente.get("http://127.0.0.1:8090/handlers", headers=pruebas)
        print(f"{'Listado':12} {r.status_code}  {r.json()['detail']}")


asyncio.run(principal())
