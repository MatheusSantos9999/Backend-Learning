"""
Demonstrates the HourlyEmployee and MonthlyEmployee classes by calculating and analyzing their wages.

Demonstra as classes HourlyEmployee e MonthlyEmployee, calculando e analisando seus salários.
"""

from brazilian_employee_salary import *


def main():
    """
    Creates MonthlyEmployee and HourlyEmployee instances, calculates their salaries, and displays the analysis.

    Cria instâncias de MonthlyEmployee e HourlyEmployee, calcula seus salários e exibe a análise.
    """
    employee1 = MonthlyEmployee('Matheus', 6500)
    employee1.salary_calculation()
    employee1.analyze_salary()

    employee2 = HourlyEmployee('Geovanna', 15, 200)
    employee2.salary_calculation()
    employee2.analyze_salary()

if __name__ == "__main__":
    main()

    