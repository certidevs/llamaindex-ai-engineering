# Lista de comprobación antes de publicar

`casos.py` son las diez preguntas con su documento esperado y `revision_config.py` la configuración
que se está revisando. `revisar.py` ejecuta las verificaciones que se pueden automatizar y deja
aparcadas las que necesitan criterio. `fallos.py` encuentra las preguntas que no recuperan su
documento con `top_k` de 3 y de 4, y `arreglar.py` cambia la configuración y vuelve a ejecutar
`revisar.py`.

Los tres solo recuperan y miden: calculan los embeddings en el equipo y no llaman al modelo de
lenguaje, así que no gastan saldo y se pueden ejecutar todas las veces que haga falta.
