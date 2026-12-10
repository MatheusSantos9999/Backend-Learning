"""
Create an in-memory SQLite SQLAlchemy engine and display the installed SQLAlchemy version.

Cria uma engine SQLite em memória com SQLAlchemy e exibe a versão instalada do SQLAlchemy.
"""

import sqlalchemy
from sqlalchemy import create_engine

print(sqlalchemy.__version__)  # Show the installed SQLAlchemy version

engine = create_engine('sqlite+pysqlite:///:memory:', echo=True)
