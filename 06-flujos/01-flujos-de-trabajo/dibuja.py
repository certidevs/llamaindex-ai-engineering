from pathlib import Path

from llama_index.utils.workflow import draw_all_possible_flows_mermaid

from urgentes import AtencionUrgentes

AQUI = Path(__file__).resolve().parent

dibujo = draw_all_possible_flows_mermaid(AtencionUrgentes)
(AQUI / "flujo.html").write_text(
    f'<meta charset="utf-8"><pre class="mermaid">{dibujo}</pre>\n'
    '<script type="module">\n'
    'import "https://cdn.jsdelivr.net/npm/mermaid@13/dist/mermaid.esm.min.mjs";\n'
    "</script>\n",
    encoding="utf-8",
)
print("Dibujo guardado en flujo.html")
