"""
Demonstrate Python's collections.namedtuple: creation, indexing/unpacking,
_make() with CSV and SQLite rows, _asdict(), _replace(), _fields composition,
defaults, subclassing with __slots__ = (), and custom field docstrings.

Demonstra o collections.namedtuple do Python: criação, indexação/desempacotamento,
_make() com linhas de CSV e SQLite, _asdict(), _replace(), composição de _fields,
defaults, subclasse com __slots__ = () e docstrings personalizadas nos campos.
"""

import csv
import io
import sqlite3
from collections import namedtuple
from datetime import datetime, timezone

Point = namedtuple("Point", ["x", "y"])
EmployeeRecord = namedtuple("EmployeeRecord", "name, age, title, department, paygrade")
InventoryItem = namedtuple("InventoryItem", ["name", "price", "updated_at"])


class EnhancedPoint(namedtuple("BasePoint", ["x", "y"])):
    """
    Immutable 2D point subclass adding a hypotenuse property without extra instance dict memory.

    Subclasse imutável de ponto 2D que adiciona a propriedade hypotenuse sem alocar __dict__.
    """

    __slots__ = ()

    @property
    def hypot(self) -> float:
        """
        Compute the Euclidean distance from the origin.

        Calcula a distância euclidiana até a origem.
        """
        return (self.x**2 + self.y**2) ** 0.5

    def __str__(self) -> str:
        """
        Return a formatted string showing coordinates and hypotenuse.

        Retorna uma string formatada exibindo coordenadas e hipotenusa.
        """
        return f"Point: x={self.x:6.3f}  y={self.y:6.3f}  hypot={self.hypot:6.3f}"


def demo_basic_namedtuple() -> None:
    """
    Show instantiation, tuple indexing, unpacking, attribute access, and dictionary unpacking.

    Mostra instanciação, indexação de tupla, desempacotamento, acesso por atributo e dict unpacking.
    """
    p = Point(11, y=22)
    x, y = p
    print("Indexed sum:", p[0] + p[1], "| Unpacked:", (x, y), "| Named sum:", p.x + p.y)
    print("Repr:", repr(p), "| getattr(p, 'x'):", getattr(p, "x"))
    print("From dict (**d):", Point(**{"x": 11, "y": 22}))


def demo_csv_and_sqlite_make() -> None:
    """
    Convert CSV rows and in-memory SQLite query rows into namedtuples using _make().

    Converte linhas de CSV e consultas SQLite em memória em namedtuples usando _make().
    """
    csv_data = io.StringIO("Alice,28,Backend Engineer,Engineering,L4\nBob,32,DBA,Data,L5\n")
    csv_employees = [EmployeeRecord._make(row) for row in csv.reader(csv_data)]
    print("From CSV:", [(emp.name, emp.title) for emp in csv_employees])

    with sqlite3.connect(":memory:") as conn:
        cursor = conn.cursor()
        cursor.execute(
            "CREATE TABLE employees (name TEXT, age INT, title TEXT, department TEXT, paygrade TEXT)"
        )
        cursor.executemany(
            "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
            [
                ("Carol", 26, "Data Engineer", "Data", "L3"),
                ("Dan", 35, "Tech Lead", "Platform", "L6"),
            ],
        )
        cursor.execute("SELECT name, age, title, department, paygrade FROM employees")
        db_employees = [EmployeeRecord._make(row) for row in cursor.fetchall()]
        print("From SQLite:", [(emp.name, emp.title) for emp in db_employees])


def demo_helpers_fields_and_defaults() -> None:
    """
    Demonstrate _make(), _asdict(), _replace(), _fields composition, defaults, and docstrings.

    Demonstra _make(), _asdict(), _replace(), composição com _fields, defaults e docstrings.
    """
    p = Point._make([11, 22])
    print("_make([11, 22]):", p, "| _asdict():", p._asdict())
    print("_replace(x=33):", Point(x=11, y=11)._replace(x=33))

    inventory = {
        "A1": InventoryItem("Keyboard", 150.0, "2026-01-01"),
        "B2": InventoryItem("Mouse", 80.0, "2026-01-01"),
    }
    new_prices = {"A1": 165.0, "B2": 85.0}
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    for partnum, record in inventory.items():
        inventory[partnum] = record._replace(price=new_prices[partnum], updated_at=now_iso)
    print("Updated inventory:", inventory)

    Color = namedtuple("Color", "red green blue")
    Pixel = namedtuple("Pixel", Point._fields + Color._fields)
    print("Pixel composed via _fields:", Pixel(11, 22, 128, 255, 0))

    Account = namedtuple("Account", ["type", "balance"], defaults=[0])
    print("Account defaults:", Account._field_defaults, "| Instance:", Account("premium"))

    Point3D = namedtuple("Point3D", Point._fields + ("z",))
    print("Point3D:", Point3D(1, 2, 3))

    Book = namedtuple("Book", ["id", "title", "authors"])
    Book.__doc__ = (Book.__doc__ or "") + ": Hardcover book in active collection"
    Book.id.__doc__ = "13-digit ISBN"
    Book.title.__doc__ = "Title of first printing"
    Book.authors.__doc__ = "List of authors sorted by last name"
    print("Book.id.__doc__:", Book.id.__doc__)


def demo_subclassing() -> None:
    """
    Demonstrate custom methods and properties on a namedtuple subclass.

    Demonstra métodos e propriedades personalizados em uma subclasse de namedtuple.
    """
    for pt in (EnhancedPoint(3, 4), EnhancedPoint(14, 5 / 7)):
        print(pt)


if __name__ == "__main__":
    demo_basic_namedtuple()
    demo_csv_and_sqlite_make()
    demo_helpers_fields_and_defaults()
    demo_subclassing()
