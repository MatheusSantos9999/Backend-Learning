"""
Represents the base Person class in a multi-file version, split from its subclasses.

Representa a classe base Person em uma versão multi-arquivo, separada de suas subclasses.
"""

class Person:
    """
    Represents a generic person with a name and age.

    Representa uma pessoa genérica com nome e idade.
    """
    def __init__(self, name = "", age = 0):
        """
        Initializes the person with a name and age.

        Inicializa a pessoa com nome e idade.
        """
        self.name = name
        self.age = age

    def have_birthday(self):
        """
        Increases the person's age by one year.

        Aumenta a idade da pessoa em um ano.
        """
        self.age += 1

        