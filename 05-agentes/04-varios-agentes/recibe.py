import asyncio

from llama_index.core.agent.workflow import AgentInput

from equipo import equipo


async def principal():
    handler = equipo().run("¿Cuánto cuestan hoy las zapatillas del pedido 56128?")
    visto = False
    async for ev in handler.stream_events():
        if isinstance(ev, AgentInput) and ev.current_agent_name == "productos":
            if visto:
                continue
            visto = True
            for mensaje in ev.input:
                texto = mensaje.content
                if not texto:
                    llamada = mensaje.blocks[0]
                    texto = f"{llamada.tool_name} {llamada.tool_kwargs}"
                print(mensaje.role.value, "->", texto.replace("\n", " "))
    print("RESPUESTA:", await handler)


asyncio.run(principal())
