"""
Demonstrate working with SQLAlchemy ORM related objects, bidirectional relationship collections,
cascading adds into Session, and relationship-based JOIN queries.

Demonstra o trabalho com objetos relacionados no SQLAlchemy ORM, coleções bidirecionais de
relacionamento, adição em cascata na Session e consultas JOIN baseadas em relacionamentos.
"""

from typing import List, Optional

from sqlalchemy import ForeignKey, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship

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

    addresses: Mapped[List["Address"]] = relationship(back_populates="user")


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
