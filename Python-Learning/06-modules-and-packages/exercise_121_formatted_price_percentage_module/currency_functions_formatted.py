"""
Provides utility functions to increase, decrease, double, and halve a price, returning a formatted string.

Fornece funções utilitárias para aumentar, diminuir, dobrar e dividir pela metade um preço, retornando uma string formatada.
"""


def increase(percentage, price):
    """
    Calculates and returns the percentage increase of a value.

    Calcula e retorna o aumento percentual de um valor formatado como moeda.

    Args:
        percentage (int): The percentage of the increase.
        price (float): The original value.

    Returns:
        str: The increased value, formatted as currency.
    """
    return f'$ {price + (price * (percentage / 100)):.2f}'


def decrease(percentage, price):
    """
    Calculates and returns the percentage decrease of a value.

    Calcula e retorna a redução percentual de um valor formatado como moeda.

    Args:
        percentage (int): The percentage of the decrease.
        price (float): The original value.

    Returns:
        str: The decreased value, formatted as currency.
    """
    return f'$ {price - (price * (percentage / 100)):.2f}'


def double(price):
    """
    Calculates and returns double the value.

    Calcula e retorna o dobro do valor formatado como moeda.

    Args:
        price (float): The value entered by the user.

    Returns:
        str: The doubled value, formatted as currency.
    """
    return f'$ {price * 2:.2f}'


def half(price):
    """
    Calculates and returns half of the value.

    Calcula e retorna a metade do valor formatado como moeda.

    Args:
        price (float): The value entered by the user.

    Returns:
        str: Half of the value, formatted as currency.
    """
    return f'$ {price / 2:.2f}'


if __name__ == "__main__":
    print(increase(10, 100))
    print(decrease(10, 100))
    print(double(100))
    print(half(100))
