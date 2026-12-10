"""
Creates an abstract Employee class with two subclasses (HourlyEmployee and MonthlyEmployee) that calculate wage based on Brazil's minimum wage and INSS deduction.

Cria uma classe abstrata Employee com duas subclasses (HourlyEmployee e MonthlyEmployee) que calculam o salário com base no salário mínimo e no desconto do INSS do Brasil.
"""

from abc import ABC, abstractmethod
import rich
from rich.panel import Panel

class Employee(ABC):
    """
    Represents an abstract employee, requiring subclasses to implement salary calculation.

    Representa um funcionário abstrato, exigindo que as subclasses implementem o cálculo do salário.
    """
    min_wage:float = 1612.00
    inss:float = 7.5

    def __init__(self, name = '', gross_salary = 0, wage = 0):
        """
        Initializes the employee with a name, gross salary, and net wage.

        Inicializa o funcionário com nome, salário bruto e salário líquido.
        """
        self.name = name
        self.gross_salary = gross_salary
        self.wage = wage

    @abstractmethod
    def salary_calculation(self):
        """
        Calculates the employee's wage after deductions. Must be implemented by subclasses.

        Calcula o salário do funcionário após os descontos. Deve ser implementado pelas subclasses.
        """
        pass

    def analyze_salary(self):
        """
        Displays a panel comparing the employee's wage to the minimum wage.

        Exibe um painel comparando o salário do funcionário com o salário mínimo.
        """
        corresponds_to_minimum_wage = self.wage / self.__class__.min_wage
        content = f'[blue]{self.name}[/blue] [purple]({self.__class__.__name__})[/purple] wage is R$ [green]{self.wage:,.2f}[/green], which corresponds to [yellow]{corresponds_to_minimum_wage:.1f} minimum wages[/yellow]'
        panel = Panel(content, title = 'Analyze Salary', title_align = 'center', width = 50)
        rich.print(panel)


class HourlyEmployee(Employee):
    """
    Represents an employee paid by the hour, with wage calculated from the hourly rate and hours worked.

    Representa um funcionário pago por hora, com salário calculado a partir da taxa horária e horas trabalhadas.
    """
    def __init__(self, name, hourly_rate = 7.37, hours_worked = 220):
        """
        Initializes the hourly employee with name, hourly rate, and hours worked.

        Inicializa o funcionário horista com nome, taxa horária e horas trabalhadas.
        """
        super().__init__(name)

        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def salary_calculation(self):
        """
        Calculates gross salary from hours worked and applies the INSS deduction to obtain net wage.

        Calcula o salário bruto a partir das horas trabalhadas e aplica o desconto do INSS para obter o salário líquido.
        """
        self.gross_salary = self.hourly_rate * self.hours_worked
        deduction = self.gross_salary * (self.inss / 100)
        self.wage = self.gross_salary - deduction
        
        
        
class MonthlyEmployee(Employee):
    """
    Represents an employee paid a fixed monthly gross salary, defaulting to the minimum wage.

    Representa um funcionário que recebe um salário bruto mensal fixo, com padrão igual ao salário mínimo.
    """
    def __init__(self, name, gross_salary = Employee.min_wage):
        """
        Initializes the monthly employee with name and monthly gross salary.

        Inicializa o funcionário mensalista com nome e salário bruto mensal.
        """
        super().__init__(name, gross_salary)
       
    def salary_calculation(self):
        """
        Applies the INSS deduction to the monthly gross salary to calculate net wage.

        Aplica o desconto do INSS ao salário bruto mensal para calcular o salário líquido.
        """
        deduction = self.gross_salary * (self.inss / 100)
        self.wage = self.gross_salary - deduction
        
        