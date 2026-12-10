"""
Defines an Employee hierarchy demonstrating polymorphic salary bonus calculations across different roles.

Define uma hierarquia de Employee demonstrando o cálculo polimórfico de bônus salarial entre diferentes cargos.
"""

from abc import ABC


class Employee(ABC):
    """
    Abstract base class representing an employee with validated name and salary attributes.

    Classe base abstrata que representa um funcionário com atributos validados de nome e salário.
    """

    def __init__(self, name: str = None, salary: float | int = 0):
        """
        Initializes an employee after validating name and salary.

        Inicializa um funcionário após validar o nome e o salário.
        """
        self.name = None
        self.__salary = 0

        self.verified_name = name
        self.salary = salary

    def calculate_bonus(self):
        """
        Calculates the default 5% bonus and returns a formatted summary string.

        Calcula o bônus padrão de 5% e retorna uma string formatada com o resumo.
        """
        bonus = self.__salary * 0.05
        return f'{self.name} earns $ {self.__salary:,.2f}, and their bonus is $ {bonus:,.2f}'

    @property
    def verified_name(self):
        """
        Returns the employee's validated name.

        Retorna o nome validado do funcionário.
        """
        return self.name

    @verified_name.setter
    def verified_name(self, name: str):
        """
        Validates that the employee name contains only letters and has more than one character.

        Valida se o nome do funcionário contém apenas letras e possui mais de um caractere.
        """
        if isinstance(name, str) and name.isalpha() and len(name) > 1:
            self.name = name
        else:
            raise ValueError('Invalid Name')

    @property
    def salary(self):
        """
        Returns the employee's current salary.

        Retorna o salário atual do funcionário.
        """
        return self.__salary

    @salary.setter
    def salary(self, value: float | int):
        """
        Updates the employee's salary, ensuring it is numeric and not lower than the current value.

        Atualiza o salário do funcionário, garantindo que seja numérico e não menor que o valor atual.
        """
        if isinstance(value, float | int):
            if value >= self.__salary:
                self.__salary = value
            else:
                raise ValueError('You cannot set a salary lower than the previous one')
        else:
            raise ValueError('Invalid value for a salary')


class Manager(Employee):
    """
    Represents a manager employee who receives a 15% salary bonus.

    Representa um funcionário gerente que recebe um bônus salarial de 15%.
    """

    def __init__(self, name: str = None, salary: float | int = 0):
        """
        Initializes a Manager with a name and salary.

        Inicializa um gerente com nome e salário.
        """
        super().__init__(name, salary)

    def calculate_bonus(self):
        """
        Calculates the manager's 15% salary bonus.

        Calcula o bônus salarial de 15% do gerente.
        """
        bonus = self.salary * 0.15
        return bonus

    def __str__(self):
        """
        Returns a formatted string showing the manager's role, salary, and bonus.

        Retorna uma string formatada exibindo o cargo, salário e bônus do gerente.
        """
        bonus = self.calculate_bonus()
        return f'{self.name} is a {self.__class__.__name__} and earns $ {self.salary:,.2f}, and their bonus is $ {bonus:,.2f}'


class Designer(Employee):
    """
    Represents a designer employee who receives a 10% salary bonus.

    Representa um funcionário designer que recebe um bônus salarial de 10%.
    """

    def __init__(self, name: str = None, salary: float | int = 0):
        """
        Initializes a Designer with a name and salary.

        Inicializa um designer com nome e salário.
        """
        super().__init__(name, salary)

    def calculate_bonus(self):
        """
        Calculates the designer's 10% salary bonus.

        Calcula o bônus salarial de 10% do designer.
        """
        bonus = self.salary * 0.10
        return bonus

    def __str__(self):
        """
        Returns a formatted string showing the designer's role, salary, and bonus.

        Retorna uma string formatada exibindo o cargo, salário e bônus do designer.
        """
        bonus = self.calculate_bonus()
        return f'{self.name} is a {self.__class__.__name__} and earns $ {self.salary:,.2f}, and their bonus is $ {bonus:,.2f}'


class Developer(Employee):
    """
    Represents a developer employee who receives an 8% salary bonus.

    Representa um funcionário desenvolvedor que recebe um bônus salarial de 8%.
    """

    def __init__(self, name: str = None, salary: float | int = 0):
        """
        Initializes a Developer with a name and salary.

        Inicializa um desenvolvedor com nome e salário.
        """
        super().__init__(name, salary)

    def calculate_bonus(self):
        """
        Calculates the developer's 8% salary bonus.

        Calcula o bônus salarial de 8% do desenvolvedor.
        """
        bonus = self.salary * 0.08
        return bonus

    def __str__(self):
        """
        Returns a formatted string showing the developer's role, salary, and bonus.

        Retorna uma string formatada exibindo o cargo, salário e bônus do desenvolvedor.
        """
        bonus = self.calculate_bonus()
        return f'{self.name} is a {self.__class__.__name__} and earns $ {self.salary:,.2f}, and their bonus is $ {bonus:,.2f}'
