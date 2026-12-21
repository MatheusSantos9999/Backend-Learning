"""
Demonstrate SQLAlchemy Core and ORM SELECT statements, filtering, joins, grouping, aliases,
subqueries, CTEs, set operations, SQL functions, window functions, and type casting.

Demonstra instruções SELECT no SQLAlchemy Core e ORM, filtros, joins, agrupamentos, aliases,
subqueries, CTEs, operações de conjunto, funções SQL, window functions e conversão de tipos.
"""

from sqlalchemy import (
    JSON,
    Column,
    ForeignKey,
    Integer,
    MetaData,
    Named,
    String,
    Table,
    TypedColumns,
    and_,
    cast,
    create_engine,
    desc,
    func,
    insert,
    literal_column,
    or_,
    select,
    text,
    type_coerce,
    union_all,
)
from sqlalchemy.dialects import mysql, oracle, postgresql
from sqlalchemy.orm import Session, aliased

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

# Basic SELECT, column expressions, and labels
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
stmt = select(("Username: " + user_table.c.name).label("username")).order_by(user_table.c.name)

with engine.connect() as conn:
    for row in conn.execute(stmt):
        print(f"{row.username}")
"""

"""
stmt = select(text("'some phrase'"), user_table.c.name).order_by(user_table.c.name)

with engine.connect() as conn:
    print(conn.execute(stmt).all())
"""

"""
stmt = select(literal_column("'some phrase'").label("p"), user_table.c.name).order_by(user_table.c.name)

with engine.connect() as conn:
    for row in conn.execute(stmt):
        print(f"{row.p}, {row.name}")
"""

# WHERE clauses, boolean operators, and JOINs
# print(user_table.c.name == "squidward")
# print(address_table.c.user_id >= 10)
# print(select(user_table).where(user_table.c.name == "squidward"))
# print(select(user_table).where(user_table.c.name == "squidward").where(address_table.c.user_id == user_table.c.id))

"""
print(
    select(Address.email).where(
        and_(
            or_(User.name == "squidward", User.name == "sandy"),
            Address.user_id == User.id,
        )
    )
)
"""

# print(select(User).filter_by(name="spongebob", fullname="Spongebob Squarepants"))
# print(select(user_table.c.name, address_table.c.email).join_from(user_table, address_table))
# print(select(user_table.c.name, address_table.c.email).join(address_table))
# print(select(address_table.c.email).select_from(user_table).join(address_table))
# print(select(func.count("*")).select_from(user_table))
# print(select(address_table.c.email).select_from(user_table).join(address_table, user_table.c.id == address_table.c.user_id))
# print(select(user_table).join(address_table, isouter=True))
# print(select(user_table).join(address_table, full=True))

# ORDER BY, GROUP BY, HAVING, and aggregate labels
# print(select(user_table).order_by(user_table.c.name))
# print(select(User).order_by(User.fullname.desc()))
# count_fn = func.count(user_table.c.id)
# print(count_fn)

"""
with engine.connect() as conn:
    result = conn.execute(
        select(User.name, func.count(Address.id).label("count"))
        .join(Address)
        .group_by(User.name)
        .having(func.count(Address.id) > 1)
    )
"""

"""
stmt = (
    select(Address.user_id, func.count(Address.id).label("num_addresses"))
    .group_by("user_id")
    .order_by("user_id", desc("num_addresses"))
)
print(stmt)
"""

# Table and ORM aliases
"""
user_alias_1 = user_table.alias()
user_alias_2 = user_table.alias()

print(
    select(user_alias_1.c.name, user_alias_2.c.name).join_from(
        user_alias_1, user_alias_2, user_alias_1.c.id > user_alias_2.c.id
    )
)
"""

"""
address_alias_1 = aliased(Address)
address_alias_2 = aliased(Address)

print(
    select(User)
    .join_from(User, address_alias_1)
    .where(address_alias_1.email == "patrick@aol.com")
    .join_from(User, address_alias_2)
    .where(address_alias_2.email == "patrick@gmail.com")
)
"""

# Subqueries, CTEs, scalar subqueries, and LATERAL joins
"""
subq = (
    select(func.count(address_table.c.id).label("count"), address_table.c.user_id)
    .group_by(address_table.c.user_id)
    .subquery()
)
print(subq)
print(subq.c.user_id, subq.c.count)

stmt = select(user_table.c.name, user_table.c.full_name, subq.c.count).join_from(user_table, subq)
print(stmt)
"""

"""
subq = (
    select(func.count(address_table.c.id).label("count"), address_table.c.user_id)
    .group_by(address_table.c.user_id)
    .cte()
)
print(subq)

stmt = select(user_table.c.name, user_table.c.full_name, subq.c.count).join_from(user_table, subq)
print(stmt)

subq = select(Address).where(~Address.email_address.like("%aol.com")).subquery()
address_subq = aliased(Address, subq)

stmt = (
    select(User, address_subq)
    .join_from(User, address_subq)
    .order_by(User.id, address_subq.id)
)

with Session(engine) as session:
    for user, address in session.execute(stmt):
        print(f"{user} {address}")
"""

"""
cte_obj = select(Address).where(~Address.email_address.like("%aol.com")).cte()
address_cte = aliased(Address, cte_obj)

stmt = (
    select(User, address_cte)
    .join_from(User, address_cte)
    .order_by(User.id, address_cte.id)
)

with Session(engine) as session:
    for user, address in session.execute(stmt):
        print(f"{user} {address}")
"""

"""
subq = (
    select(func.count(address_table.c.id))
    .where(user_table.c.id == address_table.c.user_id)
    .scalar_subquery()
    .correlate(user_table)
)
print(subq)
print(subq == 5)
"""

"""
stmt = select(user_table.c.name, subq.label("address_count"))
print(stmt)
"""

"""
stmt = (
    select(
        user_table.c.name,
        address_table.c.email,
        subq.label("address_count"),
    )
    .join_from(user_table, address_table)
    .order_by(user_table.c.id, address_table.c.id)
)
print(stmt)

with engine.connect() as conn:
    result = conn.execute(stmt)
    print(result.all())
"""

"""
subq = (
    select(
        func.count(address_table.c.id).label("address_count"),
        address_table.c.email,
        address_table.c.user_id,
    )
    .where(user_table.c.id == address_table.c.user_id)
    .lateral()
)

stmt = (
    select(user_table.c.name, subq.c.address_count, subq.c.email)
    .join_from(user_table, subq)
    .order_by(user_table.c.id, subq.c.email)
)
print(stmt)
"""

# UNION ALL and EXISTS / NOT EXISTS
"""
stmt1 = select(user_table).where(user_table.c.name == "sandy")
stmt2 = select(user_table).where(user_table.c.name == "spongebob")
u = union_all(stmt1, stmt2)

with engine.connect() as conn:
    result = conn.execute(u)
    print(result.all())

u_subq = u.subquery()
stmt = (
    select(u_subq.c.name, address_table.c.email)
    .join_from(address_table, u_subq)
    .order_by(u_subq.c.name, address_table.c.email)
)

with engine.connect() as conn:
    result = conn.execute(stmt)
    print(result.all())
"""

"""
stmt1 = select(User).where(User.name == "sandy")
stmt2 = select(User).where(User.name == "spongebob")
u = union_all(stmt1, stmt2)

orm_stmt = select(User).from_statement(u)

with Session(engine) as session:
    for obj in session.execute(orm_stmt).scalars():
        print(obj)
"""

"""
user_alias = aliased(User, u.subquery())
orm_stmt = select(user_alias).order_by(user_alias.id)

with Session(engine) as session:
    for obj in session.execute(orm_stmt).scalars():
        print(obj)
"""

"""
subq = (
    select(func.count(address_table.c.id))
    .where(user_table.c.id == address_table.c.user_id)
    .group_by(address_table.c.user_id)
    .having(func.count(address_table.c.id) > 1)
    .exists()
)

with engine.connect() as conn:
    result = conn.execute(select(user_table.c.name).where(subq))
    print(result.all())
"""

"""
subq = (
    select(address_table.c.id)
    .where(user_table.c.id == address_table.c.user_id)
    .exists()
)

with engine.connect() as conn:
    result = conn.execute(select(user_table.c.name).where(~subq))
    print(result.all())
"""

# SQL functions, dialect compilation, window functions, and table/column-valued functions
"""
print(select(func.count()).select_from(user_table))
print(select(func.lower("A String With Much UPPERCASE")))

stmt = select(func.now())

with engine.connect() as conn:
    result = conn.execute(stmt)
    print(result.all())

print(select(func.some_crazy_function(user_table.c.name, 17)))
"""

"""
print(select(func.now()).compile(dialect=postgresql.dialect()))
print(select(func.now()).compile(dialect=oracle.dialect()))
"""

"""
function_expr = func.json_object('{a, 1, b, "def", c, 3.5}', type_=JSON)
stmt = select(function_expr["def"])
print(stmt)
"""

"""
m1 = func.max(Column("some_int", Integer))
m2 = func.max(Column("some_str", String))

print(select(func.upper("lowercase") + " suffix"))
"""

"""
stmt = (
    select(
        func.row_number().over(partition_by=user_table.c.name),
        user_table.c.name,
        address_table.c.email,
    )
    .select_from(user_table)
    .join(address_table)
)

with engine.connect() as conn:
    result = conn.execute(stmt)
    print(result.all())
"""

"""
stmt = (
    select(
        func.row_number().over(order_by=user_table.c.name),
        user_table.c.name,
        address_table.c.email,
    )
    .select_from(user_table)
    .join(address_table)
)

with engine.connect() as conn:
    result = conn.execute(stmt)
    print(result.all())
"""

"""
stmt = select(
    func.group_concat(user_table.c.name).aggregate_order_by(user_table.c.name.desc())
)
print(stmt)
"""

"""
print(
    func.unnest(
        func.percentile_disc([0.25, 0.5, 0.75, 1]).within_group(user_table.c.name)
    )
)
"""

"""
stmt = (
    select(
        func.count(address_table.c.email).filter(user_table.c.name == "sandy"),
        func.count(address_table.c.email).filter(user_table.c.name == "spongebob"),
    )
    .select_from(user_table)
    .join(address_table)
)

with engine.connect() as conn:
    result = conn.execute(stmt)
    print(result.all())
"""

"""
onetwothree = func.json_each('["one", "two", "three"]').table_valued("value")
stmt = select(onetwothree).where(onetwothree.c.value.in_(["two", "three"]))

with engine.connect() as conn:
    result = conn.execute(stmt)
    print(result.all())
"""

"""
stmt = select(func.json_array_elements('["one", "two"]').column_valued("x"))
print(stmt)
"""

"""
stmt = select(func.scalar_strings(5).column_valued("s"))
print(stmt.compile(dialect=oracle.dialect()))
"""

# Type casting and type_coerce
"""
stmt = select(cast(user_table.c.id, String))

with engine.connect() as conn:
    result = conn.execute(stmt)
    print(result.all())
"""

"""
print(cast("{'a': 'b'}", JSON)["a"])
"""

s = select(type_coerce({"some_key": {"foo": "bar"}}, JSON)["some_key"])
print(s.compile(dialect=mysql.dialect()))
