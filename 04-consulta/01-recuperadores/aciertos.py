from pathlib import Path
from base import indice

marcas = ["5 a 8", "30 días", "3 años", "4,95", "crampones semiautomáticos"]
preguntas = Path("preguntas.txt").read_text(encoding="utf-8").splitlines()
for k in (1, 3, 5):
    aciertos = 0
    print(f"similarity_top_k={k}")
    for pregunta, marca in zip(preguntas, marcas):
        nodos = indice.as_retriever(similarity_top_k=k).retrieve(pregunta)
        acierto = any(marca in nodo.node.text for nodo in nodos)
        aciertos += acierto
        print(("  OK   " if acierto else "  FALLO"), pregunta)
    print("  aciertos:", aciertos, "/ 5")
