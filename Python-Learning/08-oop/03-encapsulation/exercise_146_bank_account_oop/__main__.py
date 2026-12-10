"""
Demonstrates the BankAccount class by depositing, withdrawing and changing the account holder's name.

Demonstra a classe BankAccount depositando, sacando e alterando o nome do titular da conta.
"""

from bankaccount import BankAccount
from rich import inspect


def main():
    """
    Creates a BankAccount, performs a deposit and withdrawal, updates the holder name, and inspects it.

    Cria uma BankAccount, realiza um depósito e um saque, altera o nome do titular e a inspeciona.
    """
    account = BankAccount(123, 'Geovanna', 4000)
    account.deposit(500)
    account.withdrawal(500)
    account.name = 'Matheus'

    inspect(account, methods = True, private = True)

if __name__ == "__main__":
    main()

    