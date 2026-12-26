from pathlib import Path

from llama_index.core import SQLDatabase
from llama_index.core.query_engine import NLSQLTableQueryEngine
from sqlalchemy import create_engine

from modelos import configurar_embeddings

AQUI = Path(__file__).resolve().parent

configurar_embeddings()
base = SQLDatabase(create_engine(f"sqlite:///file:{AQUI / 'brujula.db'}?mode=ro&uri=true"),
                   include_tables=["ventas"])
print(base.get_single_table_info("ventas"))
motor = NLSQLTableQueryEngine(sql_database=base, tables=["ventas"])

respuesta = motor.query("¿Cuántos pedidos están en estado Preparando?")
print(respuesta.metadata["sql_query"])
print(respuesta)
filas = base.run_sql("SELECT COUNT(DISTINCT pedido_id) FROM ventas "
                     "WHERE estado = 'Preparando'")[0]
print("Pedidos distintos:", filas)
