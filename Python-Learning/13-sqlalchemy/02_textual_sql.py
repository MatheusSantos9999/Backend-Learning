"""
Execute a basic textual SQL query using SQLAlchemy's text() construct.

Executa uma consulta SQL textual básica usando a função text() do SQLAlchemy.
"""

from sqlalchemy import create_engine, text

engine = create_engine('sqlite+pysqlite:///:memory:')

with engine.connect() as conn:
    result = conn.execute(text("SELECT 'Hello world!'"))
    print(result.all())
