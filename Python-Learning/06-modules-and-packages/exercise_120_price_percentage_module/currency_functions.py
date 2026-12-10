"""
Provides utility functions to increase, decrease, double, and halve a price.

Fornece funções utilitárias para aumentar, diminuir, dobrar e dividir pela metade um preço.
"""


def increase(percentage, price):
    """
    Calculates and returns the percentage increase of a value.

    Calcula e retorna o aumento percentual de um valor.

    Args:
        percentage (int): The percentage of the increase.
        price (float): The original value.

    Returns:
        float: The increased value.
    """
    new_percentage = percentage / 100
    increased_amount = price * new_percentage
    increased_price = price + increased_amount
    return increased_price


def decrease(percentage, price):
    """
    Calculates and returns the percentage decrease of a value.

    Calcula e retorna a redução percentual de um valor.

    Args:
        percentage (int): The percentage of the decrease.
        price (float): The original value.

    Returns:
        float: The decreased value.
    """
    new_percentage = percentage / 100
    decrease_amount = price * new_percentage
    decrease_price = price - decrease_amount
    return decrease_price


def double(price):
    """
    Calculates and returns double the value.

    Calcula e retorna o dobro de um valor.

    Args:
        price (float): The value entered by the user.

    Returns:
        float: The doubled value.
    """
    return price * 2


def half(price):
    """
    Calculates and returns half of a value.

    Calcula e retorna a metade de um valor.

    Args:
        price (float): The value entered by the user.

    Returns:
        float: Half of the value.
    """
    return price / 2
