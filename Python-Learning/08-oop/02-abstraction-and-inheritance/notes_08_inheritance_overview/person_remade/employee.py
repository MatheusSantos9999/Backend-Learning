"""
Represents the Employee subclass in its own file, importing Person from another module.

Representa a subclasse Employee em seu próprio arquivo, importando Person de outro módulo.
"""
from person import Person


class Employee(Person):
    """
    Represents an employee, a person with a position and sector.

    Representa um funcionário, uma pessoa com um cargo e setor.
    """
    def __init__(self, name, age, position, sector):
        """
        Initializes the employee with personal details, position, and sector.

        Inicializa o funcionário com dados pessoais, cargo e setor.
        """
        super().__init__(name, age)
        self.position = position
        self.sector = sector

    def clock_in(self):
        """
        Prints a message confirming the employee has clocked in.

        Imprime uma mensagem confirmando que o funcionário bateu o ponto.
        """
        print(f'{self.name} just clocked in')

