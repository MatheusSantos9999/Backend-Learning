"""
Entry point demonstrating method overriding across multiple levels of the Animal class hierarchy.

Ponto de entrada que demonstra sobrescrita de métodos em múltiplos níveis da hierarquia de classes Animal.
"""

from animal_class import *


def main():
    """
    Instantiates different animal subclasses and invokes each one's overridden make_sound() method.

    Instancia diferentes subclasses de animais e invoca o método make_sound() sobrescrito de cada uma.
    """
    a = Dog('Bandit')
    b = Cat('Mouse')
    c = Duck('Quack')
    d = Chicken('Little')
    e = Spitz('Joao')
    f = Pitbull('Kio')

    a.make_sound()
    b.make_sound()
    c.make_sound()
    d.make_sound()
    e.make_sound()
    f.make_sound()


if __name__ == "__main__":
    main()
