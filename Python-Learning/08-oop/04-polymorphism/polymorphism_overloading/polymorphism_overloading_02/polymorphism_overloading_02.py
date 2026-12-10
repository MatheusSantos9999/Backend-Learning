"""
Defines a Wallet class demonstrating operator overloading for comparisons and in-place arithmetic.

Define uma classe Wallet demonstrando sobrecarga de operadores para comparações e aritmética in-place.
"""


class Wallet:
    """
    Represents a digital wallet supporting comparison and in-place balance modification operators.

    Representa uma carteira digital com suporte a operadores de comparação e modificação in-place de saldo.
    """

    def __init__(self, value: int | float = 0):
        """
        Initializes the wallet with an initial balance.

        Inicializa a carteira com um saldo inicial.
        """
        self.__balance = value

    def __str__(self):
        """
        Returns a formatted string showing the current wallet balance.

        Retorna uma string formatada exibindo o saldo atual da carteira.
        """
        return f'Wallet Balance ${self.balance:,.2f}'

    @property
    def balance(self):
        """
        Returns the current wallet balance.

        Retorna o saldo atual da carteira.
        """
        return self.__balance

    @balance.setter
    def balance(self, value):
        """
        Prevents direct assignment to the wallet balance by raising PermissionError.

        Impede a atribuição direta ao saldo da carteira lançando PermissionError.
        """
        raise PermissionError('You cannot change wallet balance this way')

    def __eq__(self, other):
        """
        Checks whether this wallet has the same balance as another wallet.

        Verifica se esta carteira possui o mesmo saldo que outra carteira.
        """
        if self.__balance == other.__balance:
            return True
        else:
            return False

    def __iadd__(self, value: int | float):
        """
        Adds an amount to the wallet balance in place (+=) and returns the wallet.

        Adiciona um valor ao saldo da carteira in-place (+=) e retorna a carteira.
        """
        self.__balance += value
        return self

    def __isub__(self, value: int | float):
        """
        Subtracts an amount from the wallet balance in place (-=) and returns the wallet.

        Subtrai um valor do saldo da carteira in-place (-=) e retorna a carteira.
        """
        self.__balance -= value
        return self

    def __le__(self, other):
        """
        Checks whether this wallet's balance is less than or equal to another wallet's balance.

        Verifica se o saldo desta carteira é menor ou igual ao saldo de outra carteira.
        """
        if self.__balance <= other.__balance:
            return True
        else:
            return False

    def __lt__(self, other):
        """
        Checks whether this wallet's balance is strictly less than another wallet's balance.

        Verifica se o saldo desta carteira é estritamente menor que o saldo de outra carteira.
        """
        if self.__balance < other.__balance:
            return True
        else:
            return False
