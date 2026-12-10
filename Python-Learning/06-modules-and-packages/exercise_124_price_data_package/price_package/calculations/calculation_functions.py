"""
Provides utility functions to double, halve, increase, and decrease a price.

Fornece funções utilitárias para dobrar, dividir pela metade, aumentar e diminuir um preço.
"""


def double(price):
    """
    Calculates and returns the doubled value.

    Calcula e retorna o valor dobrado.

    Args:
        price (float): The value entered by the user.

    Returns:
        float: The doubled price.
    """
    return price * 2


def half(price):
    """
    Calculates and returns half of the value.

    Calcula e retorna a metade do valor.

    Args:
        price (float): The value entered by the user.

    Returns:
        float: Half of the value.
    """
    return price / 2


def increase(price, increase_percentage):
    """
    Calculates and returns the percentage increase of a value.

    Calcula e retorna o aumento percentual de um valor.

    Args:
        price (float): The original value entered by the user.
        increase_percentage (int): The percentage of increase entered by the user.

    Returns:
        float: The increased price.
    """
    increased_price = price + (price * (increase_percentage / 100))
    return increased_price


def decrease(price, decrease_percentage):
    """
    Calculates and returns the percentage decrease of a value.

    Calcula e retorna a redução percentual de um valor.

    Args:
        price (float): The original value entered by the user.
        decrease_percentage (int): The percentage of decrease entered by the user.

    Returns:
        float: The decreased price.
    """
    decreased_price = price - (price * (decrease_percentage / 100))
    return decreased_price


if __name__ == "__main__":
    print(increase(100, 10))
    print(decrease(100, 10))
    print(double(100))
    print(half(100))
