"""
Entry point demonstrating method overriding by comparing Mother, Son, and Daughter cooking behaviors.

Ponto de entrada que demonstra sobrescrita de métodos comparando os comportamentos culinários de Mother, Son e Daughter.
"""

from class_override_example import *


def main():
    """
    Creates Mother, Son, and Daughter instances and invokes do_flan() and fry_coxinha() on each.

    Cria instâncias de Mother, Son e Daughter e invoca do_flan() e fry_coxinha() em cada uma.
    """
    person1 = Mother('Jaciara')
    person2 = Son('Matheus')
    person3 = Daughter('Geovanna')

    person1.do_flan()
    person1.fry_coxinha()

    person2.do_flan()
    person2.fry_coxinha()

    person3.do_flan()
    person3.fry_coxinha()


if __name__ == "__main__":
    main()
