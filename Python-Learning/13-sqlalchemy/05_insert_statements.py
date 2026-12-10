"""
Demonstrate SQLAlchemy Core INSERT statements, bound parameters, and INSERT FROM SELECT.

Demonstra instruções INSERT no SQLAlchemy Core, parâmetros vinculados e INSERT FROM SELECT.
"""

from sqlalchemy import (
    Column,
    ForeignKey,
    MetaData,
    Named,
    String,
    Table,
    TypedColumns,
    create_engine,
    insert,
    select,
)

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

stmt = insert(user_table).values(name="Geovanna", full_name="Alves dos Santos")
print(stmt)
compiled = stmt.compile()
print(compiled.params)

"""
select_stmt = select(user_table.c.name, user_table.c.full_name + "@aol.com")

insert_stmt = insert(address_table).from_select(
    ["user_id", "email"], select_stmt
)

print(insert_stmt.returning(address_table.c.id, address_table.c.email))
"""

select_stmt = select(user_table.c.id, user_table.c.name + "aol@gmail.com")

insert_stmt = insert(address_table).from_select(
    ["user_id", "email"], select_stmt
)

print(insert_stmt)

select_stmt = select()
"""
insert_stmt = insert(address_table).returning(
    address_table.c.id, address_table.c.email
)
print(insert_stmt)
"""

"""
with engine.connect() as conn:
    result = conn.execute(
        insert(user_table),
        [
            {"name": "Geovanna", "full_name": "Alves dos Santos"},
        ],
    )
    conn.commit()
"""

"""
with engine.connect() as conn:
    result = conn.execute(stmt)
    conn.commit()

print(result.inserted_primary_key)
"""

print(insert(user_table))
