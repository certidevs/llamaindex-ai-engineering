from llama_index.core import Document
from llama_index.core.node_parser import SentenceSplitter

documento = Document(
    text=(
        "La devolución ordinaria se acepta durante los treinta días "
        "posteriores a la entrega."
    ),
    metadata={"nota": "contexto importante " * 35},
)
try:
    SentenceSplitter(chunk_size=64, chunk_overlap=0).get_nodes_from_documents(
        [documento], show_progress=False
    )
except ValueError as error:
    print(type(error).__name__, error)
