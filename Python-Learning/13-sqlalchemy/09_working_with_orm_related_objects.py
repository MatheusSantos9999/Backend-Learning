"""
Demonstrate working with SQLAlchemy ORM related objects, bidirectional relationship collections,
cascading adds into Session, relationship filters (any/has), JOIN queries, and loader strategies
(selectinload, joinedload, contains_eager, lazyload, and raise_on_sql to prevent N+1 queries).

Demonstra o trabalho com objetos relacionados no SQLAlchemy ORM, coleções bidirecionais,
adição em cascata na Session, filtros de relacionamento (any/has), consultas JOIN e estratégias
de carregamento (selectinload, joinedload, contains_eager, lazyload e raise_on_sql contra N+1).
"""

from typing import List, Optional

from sqlalchemy import ForeignKey, String, create_engine, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    Session,
    contains_eager,
    joinedload,
    lazyload,
    mapped_column,
    relationship,
    selectinload,
)

engine = create_engine("sqlite+pysqlite:///:memory:")


class Base(DeclarativeBase):
    """
    Declarative base class for ORM models.

    Classe base declarativa para modelos ORM.
    """

    pass


class User(Base):
    """
    ORM model representing a user account with related email addresses.

    Modelo ORM representando uma conta de usuário com endereços de e-mail relacionados.
    """

    __tablename__ = "user_account"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    fullname: Mapped[Optional[str]]

    addresses: Mapped[List["Address"]] = relationship(
        back_populates="user",
        lazy="selectin",
    )


class Address(Base):
    """
    ORM model representing an email address linked to a user.

    Modelo ORM representando um endereço de e-mail vinculado a um usuário.
    """

    __tablename__ = "address"

    id: Mapped[int] = mapped_column(primary_key=True)
    email_address: Mapped[str]
    user_id: Mapped[int] = mapped_column(ForeignKey("user_account.id"))

    user: Mapped["User"] = relationship(back_populates="addresses")


class Parent(Base):
    """
    Sample parent ORM model demonstrating collection loader strategies.

    Modelo ORM pai de exemplo para demonstrar estratégias de carregamento de coleções.
    """

    __tablename__ = "parent"

    id: Mapped[int] = mapped_column(primary_key=True)
    children: Mapped[List["Child"]] = relationship(lazy="selectin")


class Child(Base):
    """
    Sample child ORM model linked to Parent via foreign key.

    Modelo ORM filho de exemplo vinculado a Parent via chave estrangeira.
    """

    __tablename__ = "child"

    id: Mapped[int] = mapped_column(primary_key=True)
    parent_id: Mapped[int] = mapped_column(ForeignKey("parent.id"))


Base.metadata.create_all(engine)

u1 = User(name="pkrabs", fullname="Pearl Krabs")
a1 = Address(email_address="pearl.krabs@gmail.com")
u1.addresses.append(a1)

print("Linked user from address:", a1.user.name)

session = Session(engine)
session.add(u1)

print("User in session:", u1 in session)
print("Related address cascaded into session:", a1 in session)

session.commit()

print("Committed IDs:", u1.id, a1.user_id)
print(select(Address.email_address).select_from(User).join(User.addresses))
print(select(Address.email_address).join_from(User, Address))

session.close()

# Relationship existence filters: .any() and .has()
"""
stmt = select(User.fullname).where(
    User.addresses.any(Address.email_address == "squirrel@squirrelpower.org")
)
session.execute(stmt).all()
"""

"""
stmt = select(User.fullname).where(~User.addresses.any())
session.execute(stmt).all()
"""

"""
stmt = select(Address.email_address).where(Address.user.has(User.name == "Sandy"))
session.execute(stmt).all()
"""

# Loader strategies: selectinload, lazyload, joinedload, subqueryload, and contains_eager
"""
for user_obj in session.execute(
    select(User).options(selectinload(User.addresses))
).scalars():
    _ = user_obj.addresses

stmt = select(Parent).options(lazyload(Parent.children))
stmt = select(Parent).options(joinedload(Parent.children))
stmt = select(Parent).options(
    joinedload(Parent.children).subqueryload(Child.subelements)
)
stmt = select(Parent).options(
    lazyload(Parent.children).subqueryload(Child.subelements)
)
"""

"""
stmt = select(User).options(selectinload(User.addresses)).order_by(User.id)
for row in session.execute(stmt):
    print(
        f"{row.User.name} ({', '.join(a.email_address for a in row.User.addresses)})"
    )
"""

"""
stmt = (
    select(Address)
    .options(joinedload(Address.user, innerjoin=True))
    .order_by(Address.id)
)

for row in session.execute(stmt):
    print(f"{row.Address.email_address} {row.Address.user.name}")
"""

"""
stmt = (
    select(Address)
    .join(Address.user)
    .where(User.name == "pkrabs")
    .options(contains_eager(Address.user))
    .order_by(Address.id)
)

for row in session.execute(stmt):
    print(f"{row.Address.email_address} {row.Address.user.name}")
"""

"""
stmt = (
    select(Address)
    .join(Address.user)
    .where(User.name == "pkrabs")
    .options(joinedload(Address.user))
    .order_by(Address.id)
)
print(stmt)
"""

# Blocking implicit lazy loading (N+1 prevention) with lazy="raise_on_sql"
"""
class UserStrict(Base):
    __tablename__ = "user_account_strict"
    id: Mapped[int] = mapped_column(primary_key=True)
    addresses: Mapped[List["AddressStrict"]] = relationship(
        back_populates="user",
        lazy="raise_on_sql",
    )


class AddressStrict(Base):
    __tablename__ = "address_strict"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user_account_strict.id"))
    user: Mapped["UserStrict"] = relationship(
        back_populates="addresses",
        lazy="raise_on_sql",
    )
"""

"""
u1 = session.execute(select(User)).scalars().first()
_ = u1.addresses  # Raises InvalidRequestError when lazy="raise_on_sql"
"""

"""
u1 = (
    session.execute(select(User).options(selectinload(User.addresses)))
    .scalars()
    .first()
)
"""
