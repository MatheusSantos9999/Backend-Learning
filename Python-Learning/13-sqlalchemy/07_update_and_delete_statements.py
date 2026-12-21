"""
Demonstrate SQLAlchemy Core UPDATE and DELETE statements, bound parameters, correlated updates,
multi-table updates, VALUES expressions, affected row counts, and RETURNING clauses.

Demonstra instruções UPDATE e DELETE no SQLAlchemy Core, parâmetros vinculados, atualizações
correlacionadas, atualizações em múltiplas tabelas, expressões VALUES, contagem de linhas e RETURNING.
"""

from sqlalchemy import (
    Column,
    ForeignKey,
    MetaData,
    Named,
    String,
    Table,
    TypedColumns,
    Values,
    bindparam,
    create_engine,
    delete,
    select,
    update,
)
from sqlalchemy.dialects import mysql, postgresql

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

# Basic UPDATE and parameter binding
"""
stmt = (
    update(user_table)
    .where(user_table.c.name == "Matheus")
    .values(full_name="Matheus Alves dos Santos")
)
print(stmt)
"""

"""
stmt = update(user_table).values(full_name="Username: " + user_table.c.name)
print(stmt)
"""

"""
stmt = (
    update(user_table)
    .where(user_table.c.name == bindparam("oldname"))
    .values(name=bindparam("newname"))
)

with engine.begin() as conn:
    conn.execute(
        stmt,
        [
            {"oldname": "jack", "newname": "ed"},
            {"oldname": "wendy", "newname": "mary"},
            {"oldname": "jim", "newname": "jake"},
        ],
    )
"""

# Correlated updates, multi-table updates, VALUES, and ordered_values
"""
scalar_subq = (
    select(address_table.c.email)
    .where(address_table.c.user_id == user_table.c.id)
    .order_by(address_table.c.id)
    .limit(1)
    .scalar_subquery()
)

update_stmt = update(user_table).values(full_name=scalar_subq)
print(update_stmt)
"""

"""
update_stmt = (
    update(user_table)
    .where(user_table.c.id == address_table.c.user_id)
    .where(address_table.c.email == "matheus@aol.com")
    .values(full_name="Mat")
)
print(update_stmt)
"""

"""
update_stmt = (
    update(user_table)
    .where(user_table.c.id == address_table.c.user_id)
    .where(address_table.c.email == "geovanna@aol.com")
    .values(
        {
            user_table.c.full_name: "Gi",
            address_table.c.email: "Gi@gmail.com",
        }
    )
)
print(update_stmt.compile(dialect=mysql.dialect()))
"""

"""
values = Values(
    user_table.c.id,
    user_table.c.name,
    name="my_values",
).data([(1, "newname"), (2, "another_name"), (3, "name_name")])

update_stmt = (
    user_table.update()
    .values(name=values.c.name)
    .where(user_table.c.id == values.c.id)
)
print(update_stmt.compile(dialect=postgresql.dialect()))
"""

"""
update_stmt = update(some_table).ordered_values(
    (some_table.c.y, 20), (some_table.c.x, some_table.c.y + 10)
)
print(update_stmt)
"""

# DELETE statements and affected rowcount
"""
stmt = delete(user_table).where(user_table.c.name == "J")
print(stmt)
"""

"""
delete_stmt = (
    delete(user_table)
    .where(user_table.c.id == address_table.c.user_id)
    .where(address_table.c.email == "j@aol.com")
)
print(delete_stmt.compile(dialect=mysql.dialect()))

with engine.begin() as conn:
    result = conn.execute(
        update(user_table)
        .values(full_name="Patrick McStar")
        .where(user_table.c.name == "patrick")
    )
    print(result.rowcount)
"""

# UPDATE and DELETE with RETURNING
update_stmt = (
    update(user_table)
    .where(user_table.c.name == "Matheus")
    .values(full_name="Matheus Alves dos Santos")
    .returning(user_table.c.id, user_table.c.name)
)
print(update_stmt)

delete_stmt = (
    delete(user_table)
    .where(user_table.c.name == "c")
    .where(user_table.c.name == "j")
    .returning(user_table.c.id, user_table.c.name)
)
print(delete_stmt)
