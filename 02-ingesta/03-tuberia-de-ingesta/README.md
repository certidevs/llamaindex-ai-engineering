# La tubería de ingesta y sus transformaciones

`fichas.py` lee el catálogo, `ingesta.py` monta la tubería con sus transformaciones y
`actualizar_catalogo.py` reingesta solo lo que cambió; `medir_cache.py` comprueba que la segunda
pasada no repite trabajo y `inspeccionar_marca.py` mira qué nodos quedan marcados en el índice.
Ninguno llama a un modelo.
