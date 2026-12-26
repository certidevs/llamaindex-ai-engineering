# Otros índices y cuándo usarlos

`instrumentar.py` deja el modelo con su rastreo activado, `tabla_palabras.py` construye un índice
de palabras clave, `arbol.py` uno de resumen jerárquico y `grafo.py` un índice de conocimiento;
`comparar_resumen.py` consulta los tres con la misma pregunta y compara las respuestas.
Todos menos `instrumentar.py` llaman a la API y gastan saldo.
