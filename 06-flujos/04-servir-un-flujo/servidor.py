import asyncio
import os

from llama_agents.server import WorkflowServer

from flujo_atencion import Atencion

servidor = WorkflowServer()
servidor.add_workflow("atencion", Atencion(timeout=60, num_concurrent_runs=5))

if __name__ == "__main__":
    puerto = int(os.environ.get("PUERTO", "8080"))
    asyncio.run(servidor.serve(host="127.0.0.1", port=puerto))
