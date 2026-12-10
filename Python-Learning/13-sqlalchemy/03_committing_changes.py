"""
Demonstrate committing SQL transactions, iterating over result rows, and using SQLAlchemy Sessions.

Demonstra como confirmar transações SQL, iterar sobre linhas de resultado e usar sessões do SQLAlchemy.
"""

from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

engine = create_engine('sqlite+pysqlite:///:memory:')

"""
with engine.connect() as conn:
    conn.execute(text('CREATE TABLE items (x int, y int)'))
    conn.execute(
        text('INSERT INTO items (x, y) VALUES (:x, :y)'),
        [{"x": 1, "y": 1}],
    )
"""

"""
with engine.begin() as conn:
    conn.execute(text("CREATE TABLE items (x int, y int)"))
    conn.execute(
        text("INSERT INTO items (x, y) VALUES (:x, :y)"),
        [{"x": 3, "y": 3}],
    )

    result = conn.execute(text("SELECT x, y FROM items"))

    for row in result:
        print(f"x: {row.x}, y: {row.y}")
"""

"""
with engine.begin() as conn:
    conn.execute(text("CREATE TABLE items (x int, y int)"))
    conn.execute(
        text("INSERT INTO items (x, y) VALUES (:x, :y)"),
        [{"x": 1, "y": 1}],
    )
    result = conn.execute(text("SELECT x, y FROM items"))

    for x, y in result:
        print(f'x: {x}, y: {y}')
"""

"""
with engine.begin() as conn:
    conn.execute(text('CREATE TABLE items (x int, y int)'))
    conn.execute(
        text('INSERT INTO items (x, y) VALUES (:x, :y)'),
        [{"x": 1, "y": 1}],
    )

    result = conn.execute(text('SELECT x, y FROM items'))

    for rows in result:
        x = rows[0]
        y = rows[1]

        print(f"x: {x}, y: {y}")
"""

"""
with engine.begin() as conn:
    conn.execute(text('CREATE TABLE items (x int, y int)'))
    conn.execute(
        text('INSERT INTO items (x, y) VALUES (:x, :y)'),
        [{"x": 1, "y": 1}],
    )

    result = conn.execute(text('SELECT x, y FROM items'))

    for rows in result:
        x = rows.x
        y = rows.y

        print(f"x: {x}, y: {y}")
"""

"""
with engine.begin() as conn:
    conn.execute(text('CREATE TABLE items (x int, y int)'))
    conn.execute(
        text('INSERT INTO items (x, y) VALUES (:x, :y)'),
        [{"x": 1, "y": 1}],
    )

    result = conn.execute(text('SELECT x, y FROM items'))

    for dict_row in result.mappings():
        x = dict_row["x"]
        y = dict_row["y"]

        print(f'x: {x}, y: {y}')
"""

"""
with engine.begin() as conn:
    conn.execute(text("CREATE TABLE items (x int, y int)"))
    conn.execute(
        text("INSERT INTO items (x, y) VALUES (:x, :y)"),
        [{"x": 2, "y": 3}],
    )
    result = conn.execute(text("SELECT x, y FROM items WHERE y > :y"), {"y": 2})

    for x, y in result:
        print(f'x: {x}, y: {y}')
"""

with engine.begin() as conn:
    conn.execute(text('CREATE TABLE items (x int, y int)'))
    conn.execute(
        text('INSERT INTO items (x, y) VALUES (:x, :y)'),
        [{"x": 1, "y": 1}, {"x": 2, "y": 2}, {"x": 10, "y": 10}],
    )

stmt = text("SELECT x, y FROM items WHERE y > :y ORDER BY x, y")

"""
with Session(engine) as session:
    result = session.execute(stmt, {"y": 6})

    for row in result:
        print(f"x: {row.x}, y: {row.y}")
"""

with Session(engine) as session:
    result = session.execute(
        text("UPDATE items SET x = :x, y = :y WHERE x = :x"),
        [{"x": 1, "y": 1}, {"x": 5, "y": 5}],
    )
    session.commit()
