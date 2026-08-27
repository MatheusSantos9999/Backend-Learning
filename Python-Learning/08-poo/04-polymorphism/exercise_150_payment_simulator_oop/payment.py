from abc import ABC
from babel.numbers import format_currency
from rich import inspect

class Payment(ABC):
    def __init__(self):
        self._value = 0

    def pay(self, value):
        return f'It was not possible to process the payment'
    
    @property
    def formatted_value(self):
        return f"{format_currency(self._value, 'USD', locale='en_US')}"

    @formatted_value.setter
    def formatted_value(self, value:float|int):
        if isinstance(value, float|int):
            if value > 0:
                self._value = value
            else:
                raise ValueError('Invalid value')
        else:
            raise TypeError('This is not a number, invalid value')

    
class Cash(Payment):
    def __init__(self):
        super().__init__()

    def pay(self, value):
        self.formatted_value = value
        return f'Payment of {self.formatted_value} via {self.__class__.__name__} confirmed.'


class Credit(Payment):
    def __init__(self):
        super().__init__()

    def pay(self, value):
        self.formatted_value = value
        return f'Payment of {self.formatted_value} via {self.__class__.__name__} confirmed.'


class Pix(Payment):
    def __init__(self):
        super().__init__()

    def pay(self,value):
        self.formatted_value = value
        return f'Payment of {self.formatted_value} via {self.__class__.__name__} confirmed.'


def confirm_payment(obj, value:float|int):
    try:
        print(obj.pay(value))
        
    except:
        print(f'It was not possible to process the payment')
        

        