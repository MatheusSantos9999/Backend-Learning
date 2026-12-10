"""
Provides functions to calculate double, half, increase, and decrease of a price, then display the summary.

Fornece funções para calcular o dobro, a metade, o aumento e a redução de um preço e exibir o resumo.
"""

from ..data import table_display


def data_info(price, increase_percentage, decrease_percentage, condition):
    """
    Calculates a price's double, half, increase, and decrease, then displays a summary table.

    Calcula o dobro, a metade, o aumento e a redução de um preço e exibe a tabela de resumo.

    Args:
        price (float): The value entered by the user.
        increase_percentage (float): The increase percentage entered by the user.
        decrease_percentage (float): The decrease percentage entered by the user.
        condition (bool): True or False condition.

    Returns:
        None
    """
    new_double = double(price)
    new_half = half(price)
    new_increase = increase(price, increase_percentage)
    new_decrease = decrease(price, decrease_percentage)

    table_display.data_table(price, increase_percentage, decrease_percentage, new_double, new_half, new_increase, new_decrease, condition)


def double(price):
    """
    Calculates and returns the doubled value.

    Calcula e retorna o valor dobrado.

    Args:
        price (float): The value entered by the user.

    Returns:
        float: The doubled price.
    """
    doubled_value = price * 2
    return doubled_value


def half(price):
    """
    Calculates and returns half of the value.

    Calcula e retorna a metade do valor.

    Args:
        price (float): The value entered by the user.

    Returns:
        float: Half of the value.
    """
    halved_value = price / 2
    return halved_value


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
