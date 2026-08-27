"""
Demonstrates the BankAccount class by depositing, withdrawing and changing the account holder's name.

Demonstra a classe BankAccount depositando, sacando e alterando o nome do titular da conta.
"""

from bankaccount import BankAccount
from rich import inspect


def main():
    account = BankAccount(123, 'Geovanna', 4000)
    account.diposit(500)
    account.withdrawl(500)
    account.name = 'Matheus'

    inspect(account, methods = True, private = True)

if __name__ == "__main__":
    main()