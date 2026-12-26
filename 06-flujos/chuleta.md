# Chuleta de flujos de trabajo

| Tarea | Sintaxis | Resultado |
|---|---|---|
| Declarar un flujo | `class Mi(Workflow)` con `from workflows import Workflow, step` | La clase de los pasos |
| Marcar un paso | `@step` encima de un método asíncrono | Un paso del flujo |
| Qué pide el paso | `async def paso(self, ev: MiEvento) -> OtroEvento` | La conexión con las anotaciones |
| Varias salidas de un paso | `-> Uno | Dos \| StopEvent` | Ramas según lo que decida el paso |
| Varias copias de un paso | `@step(num_workers=4)` | Cuatro eventos a la vez |
| Arrancar | `await flujo.run(mensaje="...")` con `timeout=60` | El `result` del `StopEvent` |
| Ver los pasos mientras ocurren | `async for ev in handler.stream_events(): ...` | Los eventos publicados |
| Ver también los cambios de estado | `handler.stream_events(expose_internal=True)` | `StepStateChanged` con `ev.name` |
| Declarar un evento | `class MiEvento(Event): campo: str` | Un mensaje con forma |
| El evento de entrada | `class Consulta(StartEvent): mensaje: str` | Lo que recibe el primer paso |
| Terminar | `return StopEvent(result="...")` | La salida del flujo |
| Terminar sin redactar | `return StopEvent(result=f"PREGUNTAR: {falta}")` | Otra salida del mismo paso |
| Leer el evento de entrada | `ev.mensaje` cuando el paso pide `StartEvent` | Lo que se pasó a `run` |
| Estado compartido | `await ctx.store.set("clave", valor)` y `await ctx.store.get("clave")` | Datos de cada ejecución |
| Estado con forma | `class Estado(BaseModel): reintentos: int = 0` y `ctx: Context[Estado]` | Errores al escribir mal un campo |
| Cambiar el estado | `async with ctx.store.edit_state() as estado: estado.reintentos += 1` | Un cambio atómico |
| Un valor por defecto | `await ctx.store.get("clave", default=0)` | Sin error si falta |
| Contar reintentos y cortar | `if await ctx.store.get("reintentos") >= self.tope: return StopEvent(...)` | El bucle tiene fin |
| Publicar un avance propio | `ctx.write_event_to_stream(MiEvento(...))` | Algo que ve quien espera |
| Dibujar el flujo | `draw_all_possible_flows_mermaid(MiFlujo)` de `llama_index.utils.workflow` | El dibujo de todas las rutas |
| Medir el tiempo de un paso | `time.perf_counter()` antes y después, con `statistics.median` de varias vueltas | Una medida que no miente |
| Cortar un flujo | `await handler.cancel_run()` y capturar `WorkflowCancelledByUser` | Se para donde estaba |
| Un flujo que no termina | `WorkflowTimeoutError` al pasar el `timeout` | Un error, no un silencio |
| Servir el flujo | `WorkflowServer()` de `llama_agents.server` y `servidor.add_workflow("atencion", flujo)` | El servidor con su interfaz |
| Arrancar el servidor | `asyncio.run(servidor.serve(host="127.0.0.1", port=puerto))` | Escuchando en ese puerto |
| Pedir y esperar | `POST /workflows/atencion/run` con `{"start_event": {...}}` | La respuesta entera |
| Pedir sin esperar | `POST /workflows/atencion/run-nowait` | Un `handler_id` |
| Consultar después | `GET /handlers/<handler_id>`; devuelve 202 mientras trabaja | El resultado cuando acaba |
| Recibir el avance | `GET /events/<handler_id>?sse=false&after_sequence=-1` | Los eventos de esa ejecución |
| Ejecutar un paso a mano | `ctx = Context(flujo)` y `await flujo.decidir(ctx, evento)` | La salida de ese paso, sin modelo |

Un flujo no comprueba que la condición de una rama se pueda cumplir: si comparas con un valor que
tu modelo no devuelve, el paso nunca se ejecuta y el flujo parece correcto. Comprueba las ramas con
`probar_decidir.py`, que ejecuta el paso a mano sin gastar saldo.
