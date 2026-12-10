"""
Study notes on SQLAlchemy MetaData, Core Table definitions, ORM Declarative models, and table reflection.

Notas de estudo sobre MetaData, definições de tabelas no Core, modelos declarativos ORM e reflexão de tabelas no SQLAlchemy.
"""

from typing import List, Optional

from sqlalchemy import ForeignKey, MetaData, String, Table, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

"""
from sqlalchemy import Column, ForeignKey, Integer, MetaData, PrimaryKeyConstraint, String, Table

metadata_obj = MetaData()

user_table = Table(
    "user_account",
    metadata_obj,
    PrimaryKeyConstraint(Column("id", Integer, primary_key=True)),
    Column("name", String(200)),
    Column("fullname", String),
)

print(user_table.c.keys())

address_table = Table(
    "user_address",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("user_id", ForeignKey("user_account.id"), nullable=False),
    Column("email_address", String, nullable=False),
)
"""

"""
from sqlalchemy import Column, ForeignKey, MetaData, Named, String, Table, TypedColumns, create_engine

engine = create_engine("sqlite+pysqlite:///:memory:")

other_meta = MetaData()


class UserCols(TypedColumns):
    id: Named[int] = Column(primary_key=True)
    name: Named[str | None] = Column(String(30))
    full_name: Named[str | None]


typed_user_table = Table("user_account", other_meta, UserCols)


class AddressCols(TypedColumns):
    id: Named[int] = Column(primary_key=True)
    user_id: Named[int] = Column(ForeignKey("user_account.id"))
    email: Named[str]
    __row_pos__: tuple[int, int, str]


typed_address_table = Table("user_address", other_meta, AddressCols)

other_meta.create_all(engine)
"""

engine = create_engine("sqlite+pysqlite:///:memory:")

metadata = MetaData()

"""
class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "user_account"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    fullname: Mapped[Optional[str]]

    addresses: Mapped[List["Address"]] = relationship(back_populates="user")

    def __repr__(self) -> str:
        return f"User(id={self.id!r}, name={self.name!r}, fullname={self.fullname!r})"


class Address(Base):
    __tablename__ = "user_address"

    id: Mapped[int] = mapped_column(primary_key=True)
    email_address: Mapped[str]
    user_id = mapped_column(ForeignKey("user_account.id"))

    user: Mapped[User] = relationship(back_populates="addresses")

    def __repr__(self) -> str:
        return f"Address(id={self.id!r}, email={self.email_address!r})"


Base.metadata.create_all(engine)
"""

some_table = Table("some_table", metadata, autoload_with=engine)
