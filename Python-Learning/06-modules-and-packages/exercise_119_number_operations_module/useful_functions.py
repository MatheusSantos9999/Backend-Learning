"""
Provides utility functions to calculate the factorial, double, and triple of a number.

Fornece funções utilitárias para calcular o fatorial, o dobro e o triplo de um número.
"""


def factorial(number):
    """
    Calculates the factorial of a number.

    Calcula o fatorial de um número.

    Args:
        number (int): The number to calculate the factorial of.

    Returns:
        int: The factorial of the number.
    """
    result = 1
    for c in range(1, number + 1):
        result *= c
    return result


def double(number):
    """
    Calculates the double of a number.

    Calcula o dobro de um número.

    Args:
        number (int): The number to double.

    Returns:
        int: The doubled number.
    """
    return number * 2


def triple(number):
    """
    Calculates the triple of a number.

    Calcula o triplo de um número.

    Args:
        number (int): The number to triple.

    Returns:
        int: The tripled number.
    """
    return number * 3
