class Wallet:

    def __init__(self, value:int|float = 0):
        self.__balance = value

    def __str__(self):
        return(f'Wallet Balance ${self.balance:,.2f}')
    
    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        raise PermissionError('You cannot change wallet balance this way')

    def __eq__(self, other):
        if self.__balance == other.__balance:
            return True
        else:
            return False

    def __iadd__(self, value:int|float):
        self.__balance += value
        return self

    def __isub__(self, value:int|float):
        self.__balance -= value
        return self

    def __le__(self, other):
        if self.__balance <= other.__balance:
            return True
        else:
            return False

    def __lt__(self, other):
        if self.__balance < other.__balance:
            return True
        else:
            return False