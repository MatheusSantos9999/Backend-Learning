"""
Provides utility functions to increase, decrease, double, and halve a price, optionally formatted as currency.

Fornece funções utilitárias para aumentar, diminuir, dobrar e dividir pela metade um preço, com formatação opcional como moeda.
"""


def formatted_currency(price):
    """
    Returns the formatted currency f-string.

    Retorna o valor formatado como string de moeda.

    Args:
        price (float): The number entered by the user.

    Returns:
        str: The formatted value.
    """
    return f'$ {price:.2f}'


def increase(price, percentage, condition):
    """
    Calculates and returns the percentage increase of a value.

    Calcula e retorna o aumento percentual de um valor, opcionalmente formatado como moeda.

    Args:
        price (float): The original value.
        percentage (int): The percentage of the increase.
        condition (bool): If True, returns the formatted value (str); if False, returns the original value (float).

    Returns:
        str or float: The increased value (str or float).
    """
    increased = price + (price * (percentage / 100))

    if condition == True:
        return formatted_currency(increased)
    else:
        return increased


def decrease(price, percentage, condition):
    """
    Calculates and returns the percentage decrease of a value.

    Calcula e retorna a redução percentual de um valor, opcionalmente formatado como moeda.

    Args:
        price (float): The original value.
        percentage (int): The percentage of the decrease.
        condition (bool): If True, returns the formatted value (str); if False, returns the original value (float).

    Returns:
        str or float: The decreased value (str or float).
    """
    decreased = price - (price * (percentage / 100))

    if condition == True:
        return formatted_currency(decreased)
    else:
        return decreased


def double(price, condition):
    """
    Calculates and returns double the value.

    Calcula e retorna o dobro do valor, opcionalmente formatado como moeda.

    Args:
        price (float): The original value.
        condition (bool): If True, returns the formatted value (str); if False, returns the original value (float).

    Returns:
        str or float: The doubled value (str or float).
    """
    doubled = price * 2

    if condition == True:
        return formatted_currency(doubled)
    else:
        return doubled


def half(price, condition):
    """
    Calculates and returns half of the value.

    Calcula e retorna a metade do valor, opcionalmente formatado como moeda.

    Args:
        price (float): The original value.
        condition (bool): If True, returns the formatted value (str); if False, returns the original value (float).

    Returns:
        str or float: Half of the value (str or float).
    """
    halved = price / 2

    if condition == True:
        return formatted_currency(halved)
    else:
        return halved


if __name__ == "__main__":
    print(increase(100, 10, False))
    print(decrease(100, 10, True))
    print(double(100, True))
    print(half(100, False))
