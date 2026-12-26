# Flujos de trabajo dirigidos por eventos

`pasos.py` escribe los tres trabajos como funciones y `probar_pasos.py` los ejecuta por separado;
`flujo.py` los une con eventos y anotaciones de tipo; `comparar.py` los compara con un agente que
tiene las dos herramientas; y `urgentes.py`, `dibuja.py` y `recorre.py` añaden la rama de los
mensajes urgentes, dibujan el flujo y cuentan qué pasos se ejecutan. Todos llaman a la API y gastan
saldo menos `dibuja.py`, que solo dibuja. En `urgentes.py` la condición ya está corregida a `alta`:
la lección la escribe mal a propósito para ver por qué `derivar` no se ejecuta ni una vez.
