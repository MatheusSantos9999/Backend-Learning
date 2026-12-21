"""
Demonstrate SQLAlchemy ORM data manipulation using Session: adding objects, flushing,
committing, deleting, tracking dirty state, rolling back transactions, and closing sessions.

Demonstra manipulação de dados no SQLAlchemy ORM com Session: inserção de objetos, flush,
commit, exclusão, rastreamento de estado dirty, rollback de transações e fechamento de sessão.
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
    ORM model representing a user account.

    Modelo ORM representando uma conta de usuário.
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

squidward = User(name="squidward", fullname="Squidward Tentacles")
patrick = User(name="patrick", fullname="Patrick Star")
krabs = User(name="ehkrabs", fullname="Eugene H. Krabs")
sandy = User(name="sandy", fullname="Sandy Cheeks")

session = Session(engine)

session.add(squidward)
session.add(patrick)
session.add(krabs)
session.add(sandy)

print("Pending new objects:", session.new)

session.flush()
session.commit()

# Delete and update inside an uncommitted transaction, then roll back
patrick = session.get(User, 2)
session.delete(patrick)

print("After delete (before rollback):", session.execute(select(User).where(User.name == "patrick")).first())
print("Patrick still in session:", patrick in session)

sandy = session.execute(select(User).filter_by(name="sandy")).scalar_one()
sandy.fullname = "Sandy Squirrel"
print("Sandy is dirty:", sandy in session.dirty)

sandy_fullname = session.execute(select(User.fullname).where(User.id == 4)).scalar_one()
print("Sandy fullname after autoflush:", sandy_fullname)

session.rollback()

restored_patrick = session.execute(select(User).where(User.name == "patrick")).scalar_one()
print("Patrick restored after rollback:", restored_patrick is patrick)

session.close()
