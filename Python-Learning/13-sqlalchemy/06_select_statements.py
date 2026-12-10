"""
Demonstrate SQLAlchemy Core SELECT statements, column expressions, labels, and WHERE clauses.

Demonstra instruções SELECT no SQLAlchemy Core, expressões de coluna, rótulos e cláusulas WHERE.
"""

from sqlalchemy import (
    Column,
    ForeignKey,
    MetaData,
    Named,
    String,
    Table,
    TypedColumns,
    cast,
    create_engine,
    func,
    insert,
    literal_column,
    select,
    text,
)
from sqlalchemy.orm import Session

engine = create_engine("sqlite+pysqlite:///:memory:")

metadata_obj = MetaData()


class UserCols(TypedColumns):
    """
    Typed column schema for user account tables.

    Esquema tipado de colunas para tabelas de contas de usuário.
    """

    id: Named[int] = Column(primary_key=True)
    name: Named[str | None] = Column(String(30))
    full_name: Named[str | None]


typed_user_table = Table("user_account", metadata_obj, UserCols)


class AddressCols(TypedColumns):
    """
    Typed column schema for user email address tables.

    Esquema tipado de colunas para tabelas de endereços de e-mail de usuários.
    """

    id: Named[int] = Column(primary_key=True)
    user_id: Named[int] = Column(ForeignKey("user_account.id"))
    email: Named[str]
    __row_pos__: tuple[int, int, str]


user_table = Table("user_table", metadata_obj, UserCols)
address_table = Table("address_table", metadata_obj, AddressCols)

metadata_obj.create_all(engine)

# stmt = insert(user_table).values(name="Geovanna", full_name="Alves dos Santos")

# stmt = select(user_table).where(user_table.c.name == "Geovanna")
# print(stmt)
"""
with engine.connect() as conn:
    for row in conn.execute(stmt):
        print(row)
"""

"""
with Session(engine) as session:
    for row in session.execute(stmt):
        print(row)
"""

# print(select(user_table.c["name", "full_name"]))

"""
stmt = select(("Username" + user_table.c.name).label("username")).order_by(user_table.c.name)

with engine.connect() as conn:
    for row in conn.execute(stmt):
        print(f'{row.username}')
"""

"""
stmt = select(text("some phrase"), user_table.c.name).order_by(user_table.c.name)

with engine.connect() as conn:
    print(conn.execute(stmt).all())
"""

"""
stmt = select(literal_column("some phrase").label("p"), user_table.c.name).order_by(user_table.c.name)

with engine.connect() as conn:
    for row in conn.execute(stmt):
        print(f'{row.p}, {row.name}')
"""

print(user_table.c.name == "squidward")

print(address_table.user_id >= 10)
