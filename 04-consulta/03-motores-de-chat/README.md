# Motores de chat con memoria

`base.py` prepara el índice, `conversacion.py` abre una conversación y compara lo que sabe el
modelo con y sin contexto, `modos.py` compara los modos de memoria, `limite.py` la recorta cuando
crece, `guardar.py` la deja en disco y `dos_clientes.py` separa las conversaciones de dos
personas. Los cinco llaman a la API y gastan saldo.
