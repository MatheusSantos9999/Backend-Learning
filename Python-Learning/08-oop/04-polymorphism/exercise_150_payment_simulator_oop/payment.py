"""
Defines a Payment hierarchy simulating polymorphic payment processing across Cash, Credit, and Pix methods.

Define uma hierarquia de Payment simulando o processamento polimórfico de pagamentos nos métodos Cash, Credit e Pix.
"""

from abc import ABC
from babel.numbers import format_currency


class Payment(ABC):
    """
    Abstract base class representing a payment method with currency formatting and value validation.

    Classe base abstrata que representa um método de pagamento com formatação monetária e validação de valor.
    """

    def __init__(self):
        """
        Initializes the payment with a zero amount.

        Inicializa o pagamento com valor inicial zero.
        """
        self._value = 0

    def pay(self, value):
        """
        Returns a default message when payment processing is not implemented.

        Retorna uma mensagem padrão quando o processamento do pagamento não está implementado.
        """
        return 'It was not possible to process the payment'

    @property
    def formatted_value(self):
        """
        Returns the payment amount formatted as US dollars.

        Retorna o valor do pagamento formatado em dólares americanos.
        """
        return f"{format_currency(self._value, 'USD', locale='en_US')}"

    @formatted_value.setter
    def formatted_value(self, value: float | int):
        """
        Validates that the payment amount is a positive number before storing it.

        Valida se o valor do pagamento é um número positivo antes de armazená-lo.
        """
        if isinstance(value, float | int):
            if value > 0:
                self._value = value
            else:
                raise ValueError('Invalid value')
        else:
            raise TypeError('This is not a number, invalid value')


class Cash(Payment):
    """
    Represents a cash payment method.

    Representa um método de pagamento em dinheiro.
    """

    def __init__(self):
        """
        Initializes a Cash payment instance.

        Inicializa uma instância de pagamento em dinheiro.
        """
        super().__init__()

    def pay(self, value):
        """
        Validates the amount and returns a cash payment confirmation message.

        Valida o valor e retorna uma mensagem de confirmação de pagamento em dinheiro.
        """
        self.formatted_value = value
        return f'Payment of {self.formatted_value} via {self.__class__.__name__} confirmed.'


class Credit(Payment):
    """
    Represents a credit card payment method.

    Representa um método de pagamento com cartão de crédito.
    """

    def __init__(self):
        """
        Initializes a Credit payment instance.

        Inicializa uma instância de pagamento no crédito.
        """
        super().__init__()

    def pay(self, value):
        """
        Validates the amount and returns a credit payment confirmation message.

        Valida o valor e retorna uma mensagem de confirmação de pagamento no crédito.
        """
        self.formatted_value = value
        return f'Payment of {self.formatted_value} via {self.__class__.__name__} confirmed.'


class Pix(Payment):
    """
    Represents a Pix instant payment method.

    Representa um método de pagamento instantâneo via Pix.
    """

    def __init__(self):
        """
        Initializes a Pix payment instance.

        Inicializa uma instância de pagamento via Pix.
        """
        super().__init__()

    def pay(self, value):
        """
        Validates the amount and returns a Pix payment confirmation message.

        Valida o valor e retorna uma mensagem de confirmação de pagamento via Pix.
        """
        self.formatted_value = value
        return f'Payment of {self.formatted_value} via {self.__class__.__name__} confirmed.'


def confirm_payment(obj, value: float | int):
    """
    Polymorphically processes a payment and prints the confirmation or a failure message.

    Processa um pagamento de forma polimórfica e imprime a confirmação ou uma mensagem de falha.
    """
    try:
        print(obj.pay(value))
    except Exception:
        print('It was not possible to process the payment')
