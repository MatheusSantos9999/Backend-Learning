"""
Demonstrates the try_open function by attempting to open four different objects, only one of which fails.

Demonstra a função try_open tentando abrir quatro objetos diferentes, dos quais apenas um falha.
"""

from open_duck_typing import *


def main():
    """
    Instantiates objects of different classes and attempts to open each one using duck typing.

    Instancia objetos de classes diferentes e tenta abrir cada um usando duck typing.
    """
    a = Door()
    b = Enterprise()
    c = Egg()
    d = Rock()

    try_open(a)
    try_open(b)
    try_open(c)
    try_open(d)


if __name__ == "__main__":
    main()
