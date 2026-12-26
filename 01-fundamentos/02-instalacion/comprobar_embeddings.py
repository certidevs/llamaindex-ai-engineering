from pathlib import Path

from modelos import CACHE_EMBEDDINGS, configurar_embeddings

modelo = configurar_embeddings(mostrar_descarga=True)
vector = modelo.get_text_embedding("Una bota de montaña")
ruta = CACHE_EMBEDDINGS.relative_to(Path.home())
print(f"Caché: ~/{ruta}")
print(f"Dimensión del vector: {len(vector)}")
