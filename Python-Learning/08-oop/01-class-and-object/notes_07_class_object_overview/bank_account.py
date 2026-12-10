"""
Creates a bank account class demonstrating instance methods for deposit and withdrawal.

Cria uma classe de conta bancária demonstrando métodos de instância para depósito e saque.
"""

import rich

class BankAccount:
    """
    Creates a bank account that permits deposit and withdrawal.

    Cria uma conta bancária que permite depósito e saque.
    """

    def __init__(self, id, holder):
        """
        Initializes the bank account with an id, holder name, and a zero balance.

        Inicializa a conta bancária com um id, nome do titular e saldo zero.
        """
        self.id = id
        self.holder = holder
        self.balance = 0
    
    def __str__(self):
        """
        Displays the account creation summary, holder, and current balance.

        Exibe o resumo da criação da conta, titular e saldo atual.
        """
        print( f'\nAccount {self.id} created successfully, the balance is: $ {self.balance:,.2f}',
               f'\nid: {self.id}, holder: {self.holder}, balance: $ {self.balance:,.2f}')

    def deposit(self, deposit):
        """
        Adds the given amount to the account balance.

        Adiciona o valor informado ao saldo da conta.
        """
        self.balance += deposit

    def withdrawal(self, withdrawal):
        """
        Withdraws the given amount from the balance if sufficient funds are available.

        Saca o valor informado do saldo se houver fundos suficientes disponíveis.
        """
        if withdrawal > self.balance:
            print ('\nWithdrawal not authorized')
        else:
            print('\nWithdrawal authorized')
            self.balance -= withdrawal


account1 = BankAccount(112, 'Jose')
account1.deposit(5000)
account1.withdrawal(100)

rich.inspect(account1) 