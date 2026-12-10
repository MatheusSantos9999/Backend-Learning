"""
Creates a BankAccount class demonstrating encapsulation with a hashed password protecting withdrawals and name changes.

Cria uma classe BankAccount demonstrando encapsulamento com uma senha hash protegendo saques e alterações de nome.
"""

import hashlib
from pwinput import pwinput


class BankAccount:
    """
    Represents a bank account with a protected id and holder, a private balance, and a password-protected hash.

    Representa uma conta bancária com id e titular protegidos, saldo privado, e um hash protegido por senha.
    """
    def __init__(self, account_id:int, name:str = None, balance:float = 0, key:str = None):
        """
        Initializes the bank account with id, holder name, balance, and a SHA-256 hashed password.

        Inicializa a conta bancária com id, nome do titular, saldo e uma senha com hash SHA-256.
        """
        self._id = account_id # Protected (#)
        self._holder = name # Protected (#)
        self.__balance = balance # Private (-)
        

        if key is None or len(key) < 6:
            while True:

                key = pwinput(prompt = 'Enter the password to create the account: ', mask = '*')
                self.__hash = hashlib.sha256(key.encode('utf-8')).hexdigest()

                if len(key) >= 6:
                    print(f'Account: {account_id} created successfully. Current balance of ${balance}')
                    break
        else:

            self.__hash = hashlib.sha256(key.encode('utf-8')).hexdigest()
            print(f'Account: {account_id} created successfully. Current balance of ${balance}')


    def ask_password(self) -> str:
        """
        Prompts the user for a password with masked input, retrying until it has at least 6 characters.

        Solicita ao usuário uma senha com entrada mascarada, repetindo até que tenha pelo menos 6 caracteres.
        """
        while True:
            key = pwinput(prompt = 'Enter the password: ', mask = '*')

            if len(key) >= 6:
                break
        
        return key


    def verify_password(self, key: str = None):
        """
        Checks whether the given password matches the stored hash.

        Verifica se a senha informada corresponde ao hash armazenado.
        """
        key = hashlib.sha256(key.encode('utf-8')).hexdigest()

        if key != self.__hash:
            return False
        else:
            return True

        
    def __str__(self):
        """
        Returns a string representation of the account's internal attribute dictionary.

        Retorna uma representação em string do dicionário de atributos internos da conta.
        """
        return f'Current status: {self.__dict__}'

    
    def deposit(self, value):
        """
        Adds the given value to the account balance.

        Adiciona o valor informado ao saldo da conta.
        """
        self.__balance += value


    def withdrawal(self, value: float, key: str = None ):
        """
        Withdraws the given value from the account balance, after verifying the password.

        Saca o valor informado do saldo da conta, após verificar a senha.
        """

        if key == None:
            key = self.ask_password()
        
        if self.verify_password(key):
            if value > self.__balance:
                print(f'Denied withdrawal of $ {value:,.2f} of account {self._id}: Insufficient balance')

            else:
                self.__balance -= value
                print(f'Withdrawal of $ {value:,.2f} authorized in account {self._id}')

        else:
            print('Wrong Password. Withdrawal denied')

    @property
    def name(self):
        """
        Returns the account holder's name.

        Retorna o nome do titular da conta.
        """
        return self._holder

    @name.setter
    def name(self, name):
        """
        Changes the account holder's name, after verifying the password.

        Altera o nome do titular da conta, após verificar a senha.
        """

        key = self.ask_password()

        if self.verify_password(key):

            self._holder = name
            print('Name changed successfully')

        else:
            print('Invalid Password. Name cannot be changed')

            