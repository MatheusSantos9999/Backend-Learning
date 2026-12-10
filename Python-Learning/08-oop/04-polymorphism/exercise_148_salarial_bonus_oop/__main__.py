"""
Entry point demonstrating employee salary updates and polymorphic bonus calculation.

Ponto de entrada que demonstra atualização salarial de funcionários e cálculo polimórfico de bônus.
"""

from salarial_bonus import Manager, Designer, Developer


def main():
    """
    Creates a Manager instance, updates their salary, and prints the resulting summary.

    Cria uma instância de Manager, atualiza seu salário e imprime o resumo resultante.
    """
    person1 = Manager('Jo', 6000)

    person1.salary = 7000
    print(person1)


if __name__ == "__main__":
    main()
