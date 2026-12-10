"""
Demonstrates duck typing by attempting to double a mixed list of objects and displaying their resulting states.

Demonstra duck typing tentando dobrar uma lista mista de objetos e exibindo seus estados resultantes.
"""

from double_number import *


def main():
    """
    Creates instances of various types, applies try_doubling polymorphically, and prints each object.

    Cria instâncias de vários tipos, aplica try_doubling de forma polimórfica e imprime cada objeto.
    """
    a = Number(200)
    b = Text('Grasshopper')
    c = List([1, 2, 3])
    d = Paper()
    e = House()

    list_objects = [a, b, c, d, e]

    for obj in list_objects:
        if obj != d:
            try_doubling(obj)

        print(obj)


if __name__ == "__main__":
    main()
