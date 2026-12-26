# Módulo 6. Flujos de trabajo

- [01. Flujos de trabajo dirigidos por eventos](01-flujos-de-trabajo/): los pasos como eventos unidos por anotaciones, la rama de los mensajes urgentes y la comparación con un agente.
- [02. Estado, ramas y bucles](02-estado-y-ramas/): el estado compartido entre pasos, las ramas que deciden con lo que trae la búsqueda, el tope de reintentos y cómo se prueba un paso sin modelo.
- [03. Un flujo que procesa documentos de principio a fin](03-flujo-de-documentos/): repartir, leer, etiquetar e indexar una carpeta entera sin repetir lo que ya está y con varios ficheros a la vez.
- [04. Ejecutar un flujo como servicio](04-servir-un-flujo/): publicar el flujo con el servidor oficial, las tres formas de pedirlo, el estado por petición y las claves y límites delante.

Casi todos los ficheros llaman a un modelo y gastan saldo; `dibuja.py`, `mezcla.py`, `mal_escrito.py`
y `probar_decidir.py` no hacen llamadas. Los de la lección de servir un flujo necesitan además el
servidor levantado en otra terminal.
