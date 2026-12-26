# Chuleta de agentes

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Crear un agente | `FunctionAgent(tools=[...], system_prompt="...", streaming=False)` | El agente con sus herramientas |
| Preguntar | `handler = agente.run(pregunta)` | Un handler asíncrono |
| Ver los pasos | `async for ev in handler.stream_events(): ...` | Los eventos mientras ocurren |
| Coger la respuesta | `await handler` | El texto final del bucle |
| Leer lo que pidió el modelo | `ev.tool_name`, `ev.tool_kwargs` en `ToolCall` | La llamada de cada ronda |
| Leer lo que devolvió | `ev.tool_output.content` en `ToolCallResult` | El resultado de la herramienta |
| Pedir los pasos internos | `FunctionAgent(..., verbose=True)` | Lo que escribe LlamaIndex |
| Pedir una herramienta por ronda | `allow_parallel_tool_calls=False` | Las llamadas van de una en una |
| El esquema que lee el modelo | `FunctionTool.from_defaults(f).metadata.to_openai_tool()["function"]` | Nombre, descripción y parámetros |
| Cambiar nombre y descripción | `FunctionTool.from_defaults(f, name="estado_del_pedido", description="...")` | Lo que ve el modelo |
| Un índice como herramienta | `QueryEngineTool.from_defaults(motor, name="normas", description="...")` | Una herramienta con el parámetro `input` |
| La descripción de una herramienta | `herramienta.metadata.description` | Lo único que lee el modelo para elegir |
| Memoria entre preguntas | `Memory.from_defaults(session_id="mostrador", token_limit=8000)` y `agente.run(pregunta, memory=memoria)` | La conversación dura |
| Ver la memoria | `await memoria.aget()` | Los mensajes guardados, con las llamadas |
| Tope de rondas | `agente.run(pregunta, max_iterations=2)` | Lanza `WorkflowRuntimeError` al llegar |
| Redactar al llegar al tope | `agente.run(pregunta, max_iterations=2, early_stopping_method="generate")` | Respuesta sin los resultados de esa ejecución |
| Contar las llamadas | `contador = TokenCountingHandler()` y `Settings.callback_manager = CallbackManager([contador])` | `len(contador.llm_token_counts)` |
| Empezar a contar de cero | `contador.reset_counts()` | Antes de cada pregunta |
| Los tokens de cada ronda | `contador.prompt_llm_token_count`, `contador.completion_llm_token_count` | De ahí sale el coste |
| Pedir permiso a una persona | `await ctx.wait_for_event(HumanResponseEvent, waiter_id="anular-1", waiter_event=InputRequiredEvent(prefix="..."))` | La función se para hasta que respondes |
| Contestar el permiso | `handler.ctx.send_event(HumanResponseEvent(response="s"))` | La función se ejecuta otra vez |
| Publicar una herramienta por MCP | `MCPServer("tienda")` con `@servidor.tool()` y `servidor.run(transport="stdio")` | Un servidor que habla por la salida estándar |
| Usar un servidor MCP | `BasicMCPClient("uv", args=["run", "python", "servidor.py"])` y `await McpToolSpec(client=cliente).to_tool_list_async()` | Las herramientas del servidor |
| Las herramientas de un paquete | `GmailToolSpec().to_tool_list()` | Lo que trae ese paquete |
| Montar un equipo | `AgentWorkflow(agents=[pedidos, productos], root_agent="pedidos")` | Uno de los agentes empieza |
| Ceder la conversación | `FunctionAgent(..., name="pedidos", description="...", can_handoff_to=["productos"])` | Añade la herramienta `handoff` |
| Quién atiende cada turno | `ev.current_agent_name` en `AgentInput` | El agente que tiene la conversación |
| Un agente con otro modelo | `FunctionAgent(..., llm=otro_modelo)` | Cada agente puede usar el suyo |

Antes de dar herramientas a un agente, imprime su esquema y comprueba que los nombres se repiten y
que las descripciones dicen qué hay dentro: de eso vive la elección del modelo.
