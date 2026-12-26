import asyncio

from llama_index.core.agent.workflow import AgentInput, ToolCall

from equipo import equipo


async def principal():
    handler = equipo().run("¿Cuánto valen las Botas Aneto?")
    actual = ""
    async for ev in handler.stream_events():
        if isinstance(ev, AgentInput):
            actual = ev.current_agent_name
        elif type(ev) is ToolCall:
            print(f"{actual} llama a {ev.tool_name} {ev.tool_kwargs}")
    print("RESPUESTA:", await handler)


asyncio.run(principal())
