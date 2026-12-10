"""
Demonstrates that Python's protected and private attributes can still be accessed from outside the class,
showing that __balance = 0 creates a new attribute instead of overwriting the mangled private one.

Demonstra que os atributos protegidos e privados do Python ainda podem ser acessados de fora da classe,
mostrando que __balance = 0 cria um atributo novo em vez de sobrescrever o atributo privado com name mangling.
"""

import rich
from bank_account import *


def main():
    """
    Creates a BankAccount, demonstrates deposit and withdrawal, and illustrates attribute access and name mangling.

    Cria uma BankAccount, demonstra depósito e saque e ilustra o acesso a atributos e o name mangling.
    """
    BankAccount1 = BankAccount(112, 'Jose')
    BankAccount1.deposit(-5000)
    BankAccount1.withdrawal(-100)
    BankAccount1._holder = 'Peter' # Don't modify this way, out of respect for "Consenting Adults"
    BankAccount1.__balance = 0 # This creates a NEW attribute, it does not overwrite the real private balance

    rich.print(BankAccount1)

if __name__ == "__main__":
    main()

