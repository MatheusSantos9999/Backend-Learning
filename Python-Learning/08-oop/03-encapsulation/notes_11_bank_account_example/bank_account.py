"""
Creates a bank account example demonstrating Python's "consenting adults" philosophy on encapsulation.

Cria um exemplo de conta bancária demonstrando a filosofia "consenting adults" (adultos que consentem) do Python sobre encapsulamento.
"""

class BankAccount:
    """
    Creates a bank account that permits deposit and withdrawal.

    Cria uma conta bancária que permite depósito e saque.
    """

    def __init__(self, id, holder):
        """
        Initializes the bank account with public id, protected holder, and private zero balance.

        Inicializa a conta bancária com id público, titular protegido e saldo privado zerado.
        """
        self.id = id # public (+)
        self._holder = holder # protected (#)
        self.__balance = 0 # private (-)
    
    def __str__(self):
        """
        Returns the account's current status as a string representation of its attributes.

        Retorna o status atual da conta como uma representação em string de seus atributos.
        """
         
        return f'Current status of account: {self.__dict__}'

    def deposit(self, deposit):
        """
        Adds the absolute value of the given amount to the balance.

        Adiciona o valor absoluto do montante informado ao saldo.
        """
        deposit = abs(deposit)
        self.__balance += deposit
        

    def withdrawal(self, withdrawal):
        """
        Withdraws the absolute value of the given amount from the balance, if authorized.

        Saca o valor absoluto do montante informado do saldo, se autorizado.
        """
        withdrawal = abs(withdrawal)

        if withdrawal > self.__balance:
            print ('\nNot authorized withdrawal')
        else:
            print('\nAuthorized withdrawal')
            self.__balance -= withdrawal

            