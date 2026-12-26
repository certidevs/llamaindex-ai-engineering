from pathlib import Path

from llama_index.core import PromptTemplate, SQLDatabase
from llama_index.core.query_engine import NLSQLTableQueryEngine
from sqlalchemy import create_engine

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent

configurar_embeddings()
base = SQLDatabase(create_engine(f"sqlite:///file:{AQUI / 'brujula.db'}?mode=ro&uri=true"),
                   include_tables=["ventas"])

DESCRIPCION = (
    "Cada fila es un producto de un pedido: un pedido con tres productos ocupa tres filas. "
    "Para contar pedidos usa COUNT(DISTINCT pedido_id). total es el importe del pedido "
    "completo y se repite en cada una de sus filas. fecha es cuando se hizo el pedido, con "
    "hora ('AAAA-MM-DD HH:MM'); no se guarda cuándo salió el paquete. "
    "estado puede ser Preparando, En camino, Entregado, Devuelto o Cancelado. "
    "Hoy es 2026-01-02.")

EJEMPLOS = PromptTemplate(
    "Escribe una consulta {dialect} para responder la pregunta. Usa solo estas tablas:\n"
    "{schema}\n\n"
    "Pregunta: ¿Cuántos pedidos se hicieron el 24 de diciembre de 2025?\n"
    "SQLQuery: SELECT COUNT(DISTINCT pedido_id) FROM ventas "
    "WHERE date(fecha) = '2025-12-24'\n"
    "Pregunta: ¿Cuánto suman los pedidos de noviembre de 2025?\n"
    "SQLQuery: SELECT SUM(total) FROM (SELECT DISTINCT pedido_id, total FROM ventas "
    "WHERE fecha >= '2025-11-01' AND fecha < '2025-12-01')\n\n"
    "Pregunta: {query_str}\n"
    "SQLQuery: ")


def motor(con_ayuda):
    ayuda = {}
    if con_ayuda:
        ayuda = {"context_query_kwargs": {"ventas": DESCRIPCION},
                 "text_to_sql_prompt": EJEMPLOS}
    return NLSQLTableQueryEngine(sql_database=base, tables=["ventas"],
                                 synthesize_response=False, **ayuda)
